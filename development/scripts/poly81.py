"""HW80 or HW81. Run the actual DSP payload through the block runner. Usage: poly81.py revision scene voices blocks."""
from pathlib import Path
import tempfile,math,json,struct,sys
import synth_lab as lab
import emu_cushion as ec
from emu_cushion import R as m,fx,dsp,G,m2,m4,FR,PP
from op4_layout import params,packed
from dnfw.image import bootstream
out=Path('../benchmarks/op4')
dk=m.m1.Digikit(Path('../emulator/digikit-6f812e9'))
fx.bind('../emulator/digikit-6f812e9/tools')
m4.IMAGE=Path('../firmware/Digitone_II_OS1.11.syx').resolve()
stock=m.m1.dn2_section7(m4.IMAGE)
sound,machines=m4.init_sound(m4.IMAGE)
rev,scene,n,blocks=sys.argv[1:5]
n,blocks=int(n),int(blocks)
assert rev in ('80','81') and 1<=n<=16
pkg=Path(f'../builds/OP4-HW{rev}-candidate.syx' if rev!='74' else '../builds/HW74/DN2-HW74-OS1.11.syx')
image=lab.load(pkg.read_bytes()).container.find(7).unpack()
print(pkg,lab.hashlib.sha256(pkg.read_bytes()).hexdigest(),scene,n,blocks,flush=True)
with tempfile.TemporaryDirectory(dir=m.OUT) as tmp:
 snap,source=m.snapshot_path(dk,stock,Path(tmp))
import op4_image,dataclasses
op4_image.md_only()
from dnfw.md import bench as MDB
from dnfw.perc import live
machine=m.Image(dk,image)
init=fx.sr.load_snapshot(str(snap),source.memory)
init.data=machine.memory
init.state=dataclasses.replace(init.state,concrete=machine.memory)
layout=live.layout()
L=layout.md
for a,w in MDB.table_mem(L).items():
 if L.tables<=a<L.tables+op4_image.MD.Z_N*4:m2.poke(init.state,a,w)
m2.poke(init.state,L.C["fill"],op4_image.MD.Z_N)

# Relocate the two R8=EMUCLK reads in the rebuilt object by opcode.
old=dsp.objects()['perc']
new=bootstream.read_span(image,dsp.PERC_L2_LOAD,len(old))
sites=[];found=[]
for pc,reg in ec.clock_sites():
 if dsp.PERC_SW<=pc<dsp.PERC_SW+len(old)//2:
  j=(pc-dsp.PERC_SW)*2
  assert reg=='R8'
  op=old[j-4:j]
  found.extend([i for i in range(0,len(new),2) if new[i:i+4]==op])
 elif not dsp.SMP_SW<=pc<dsp.SMP_SW+dsp.SMP_L2_SPAN//2:sites.append((pc,reg))
meter=bootstream.read_span(image,dsp.SMP_L2_LOAD,710)
clocks=[i for i in range(0,len(meter),2) if meter[i:i+4]==op]
assert len(clocks)==2,clocks
sites.extend((dsp.SMP_SW+i//2+2,'R8') for i in clocks)
print('clock offsets',found,flush=True)
assert len(set(found))==2
sites.extend((dsp.PERC_SW+i//2+2,'R8') for i in set(found))
counts,undo=m._count_memory()
import lpg_dsp as F
defaults={int(k):{int(i):x for i,x in v.items()} for k,v in json.loads(
 Path('../builds/HW74/checks/initial.json').read_text()).items()}
groups={'wtmix':[5,6,7,8,9,10,11,12,13,14]+[1]*6, 'mix':[5,6,7,8,9,10,11,12,13,14,0,1,2,3,8,10],
        'legacy':[8,9,10]*5+[8], 'stocks':[0,1,2,3]*4,
        'custom':[5,6,7,8,9,10,11,12,13,14,8,8,9,9,10,10],
        'load':[6,7,8,9,10,13,5,11,12,14,6,7,8,9,10,13]}
groups['duo']=[14]+[13]*15
groups['route']=[12,13,14,0]
groups['compare']=[13,14]
groups['kickfirst']=[14,13]
groups['wtctrl']=[5,6,7,8,9,10,11,12,11,12]+[1]*6
kind,_,variant=scene.partition('-')
types=(groups[kind] if kind in groups else [int(kind)]*16)[:n]
notes=[60,64,67,71,74,77,81,84]
if variant in ('chord','pulse','roll'):
 notes=[36,40,43,47,50,53,57,60,64,67,71,74,77,81,84,88]
if kind=='duo':notes=[60]+notes
if variant=='pulse':
 import types as modules
 cf=modules.ModuleType('cf')
 import re
 cfsrc,hits=re.subn(r"fw=load\(Path\('[^']+'\).read_bytes\(\)\)",f"fw=load(Path('{pkg}').read_bytes())",Path("scripts/op4_coldfire.py").read_text())
 if rev=='80':cfsrc=cfsrc.replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw81/env.json')
 assert hits==1
 exec(cfsrc,cf.__dict__)
 assert cf.fw.container.find(7).unpack()==image
 cfbase=0x80005e60
 def half(address,v):cf.u.mem_write(address,struct.pack('>H',v))
 half(cfbase+216,120*120)
 for i,ty in enumerate(types):
  key=cf.kit+52+1163*i
  cf.put(0x800052a8+i*4,key)
  cf.u.mem_write(key+222,bytes([ty]))
  for k,x in [(8,5<<8),(9,16<<8),(10,0),(11,5<<8),(12,64<<8),(14,256),(15,127<<8),(16,0x7f68|(i%8)),(17,0xf789),(18,0x0ae7),(19,0xf0af)]:
   cf.call(cf.env['ext_set'],key,k,x)
def trig(b,t):
 return (b==1+t//4 or b==6) if variant=='roll' else b in (1,5,9,13)
def frame(b):
 f=FR.init_frame(sound,4)
 for t,ty in enumerate(types):
  f.header(FR.MACHINE,t,ty)
  f.header(FR.NOTE,t,notes[t%len(notes)]<<8)
  f.header(52,t,100<<8)
  f.sound(t,defaults[ty] if ty>=5 else machines[ty])
  f.param(t,90,110<<8)
  if trig(b,t):f.trigger(t)
  if variant=='move' and ty==7:
   import wave_layout as wave
   for j,k in [(0,(17*b+7*t)%128),(1,(31*b)%128),(4,(19*t+7*b)%128),(6,[0,32,96,127][t%4]),(16,b%4)]:
    f.param(t,wave.slots[j],wave.raw(j,k))
 if variant=='pulse':
  half(cfbase+34,sum(1<<t for t in range(n) if trig(b,t)))
  for t in range(n):half(cfbase+348+146*t,110<<8)
  cf.call(cf.env['env_tick'])
  tap['gain']=[cf.rd(cfbase+348+146*t)>>16 for t in range(n)]
  for t,gain in enumerate(tap['gain']):f.param(t,90,gain)
 if variant in ('perf','brake','combo'):
  # Full throttle, then both groups of four voices per half of the mask.
  tx=0xfe80
  if variant in ('perf','combo') and b%2:
   tx=([1,2,3,5][(b>>1)&3]<<12)|0xe80|91
  f.put(2570,tx)
 return f
state=init
top=m2.word_reg(init,'I7')
after=0
def cycles(r):return int(r.steps_n+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
def w(a):return m2.word(r.state,a) or 0
def entry(r):
 # Same simulated block clock inputs as hw50_timed, no changes to skip mask or guard.
 m2.poke(r.state,G.MARK0,base)
 m2.poke(r.state,G.AFTER,after)
def tick(r,end):
 ticks.append(cycles(r))
 if end:
  assert len(ticks)>1 and w(layout.C['t'])==pending[0]

  rendered.append([w(layout.C['t']),ticks[-1]-ticks[-2],w(layout.C['mskip'])])
 else:pending[0]=w(layout.C['t'])
 r.state.uregs[fx.UREG_CODES['R8']]=fx.Const(base+ticks[-1])
def capture(r):
 counts['on']=False
 peaks=[];hashes=[]
 for t in range(n):
  ptr=w(PP.BUFFERS+4*t)
  x=struct.pack('<32I',*(w(ptr+4*i) for i in range(32)))
  samples=struct.unpack('<32f',x)
  if variant=='detail' and t==12:tap['wt12']=x.hex()
  if not all(map(math.isfinite,samples)):
   assert types[t]<4,(b,t,samples)
   tap.setdefault('stock_nonfinite',[]).append(t)
   peaks.append(None)
  else:peaks.append(max(map(abs,samples)))
  hashes.append(lab.hashlib.sha256(x).hexdigest())
 tap.update(peak=peaks,pcm=hashes,guard_mask=w(G.SKIPMASK))
 counts['on']=True
hooks={pc:(lambda r,reg=reg:r.state.uregs.__setitem__(fx.UREG_CODES[reg],fx.Const(base+cycles(r)))) for pc,reg in sites}
hooks[dsp.PERC_SW]=entry
hooks[F.SW]=capture
if kind in ('compare','kickfirst'):
 def watch_amp(r):
  global amp_track
  counts['on']=False
  ptr=m2.word_reg(r,'R12')
  amp_track=next((t for t in range(n) if w(PP.BUFFERS+4*t)==ptr),None)
  counts['on']=True
 def after_amp(r):
  if amp_track is None:return
  counts['on']=False
  ptr=w(PP.BUFFERS+4*amp_track)
  data=struct.pack('<32I',*(w(ptr+4*i) for i in range(32)))
  samples=struct.unpack('<32f',data)
  assert all(map(math.isfinite,samples))
  tap.setdefault('amp_out',{})[amp_track]=[lab.hashlib.sha256(data).hexdigest(),max(map(abs,samples))]
  counts['on']=True
 amp_track=None
 hooks[m.m3.AMP_STAGE]=watch_amp
 hooks[m.AMP_RETURN]=after_amp
if rev in ('76','77'):
 from dnfw.waverider import voice as V
 def observe_route(r):
  counts['on']=False
  tap['route']=[w(V.TRACKS+V.TRACK_MACHINE+t*V.TRACK_STRIDE) for t in range(n)]
  counts['on']=True
 def fm_call(r):
  slot,rem=divmod(m2.word_reg(r,'R8')-V.TRACKS,V.TRACK_STRIDE)
  assert not rem
  tap.setdefault('fm_slots',[]).append(slot)
 hooks[m.m3.DISPATCH]=observe_route
 hooks[V.MACHINE_RENDER[0]]=fm_call
for off in set(found):hooks[dsp.PERC_SW+off//2+2]=lambda r,end=(off==max(found)):tick(r,end)
fix=m.fixups(hooks)
for b in range(blocks):
 base=(b+1)*ec.P
 ticks=[];rendered=[];tap={};pending=[None]
 r=m4.unpack_call(state,frame(b).to_bytes(),i7=top)
 counts.update(on=True,L1=0,L2=0,DDR=0)
 result=fx.run(r,8000000,fix)
 counts['on']=False
 assert result[0]=='halt' and result[1].pc_sw==m4.UNPACK_RETURN,result
 total=int(result[2]+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
 if rev in ('80','81'):
  import live77_dsp as z
  tap['perf']=[w(z.BRAKE),w(z.SPEED),w(z.WPOS),w(z.ACTIVE),sum(w(z.COLOUR+4*j)!=0 for j in range(16))]
 if variant in ('post','live','stop','cross','combo'):
  assert rev in ('80','81')
  idx=w(0x268A38)
  # Run the routine reached from the actual driver, with the original
  # stack return word, after the normal engine and bus summation.
  if variant not in ('post','combo'):
   m2.poke(r.state,z.BRAKE,127)
   if variant=='stop':
    m2.poke(r.state,z.SPEED,32768)
   if variant=='cross':
    m2.poke(r.state,z.SPEED,16480)
    m2.poke(r.state,z.LAG,(z.SPAN+400)<<15)
    for n1 in range(2):
     for i1 in (0,z.SPAN):
      for s1 in range(-50,51):
       off=(w(z.WPOS)//4-(z.SPAN+400)+i1+s1)%z.N
       m2.poke(r.state,z.RING+4*(z.N*n1+off),0x3c800000)
  if variant=='live' and b==0:
   m2.poke(r.state,z.SPEED,15920)
  # The emulated stock FX return is not finite in the initial snapshot.
  # Supply known stereo at its actual output just like step_main in m5.
  # This is a DRIVER test, not a reconstruction of the stock FX.
  tap['source']='stereo fixture at MIX_BUF'
  for j in range(64):
   t=b*32+j%32
   v=.29*math.sin((.09 if j<32 else .051)*t)+.12*math.exp(-t/250)*math.cos(.23*t)
   m2.poke(r.state,z.MIX_BUF+4*j,struct.unpack('<I',struct.pack('<f',v))[0])
  before=struct.pack('<64I',*(w(z.MIX_BUF+4*i) for i in range(64)))
  tap['before_dac']=lab.hashlib.sha256(before).hexdigest()
  tap['peak_in']=max(map(abs,struct.unpack('<64f',before)))
  r=r.fresh_call(dsp.PVMIX_SITE_SW,regs={'R4':0x2c0478+(idx<<8),'R13':4})
  counts.update(on=True,L1=0,L2=0,DDR=0)
  how=fx.run(r,400000,fx.Fixups(),stop_at=[0x1C9D3F])
  assert how[0]=='stop',how
  tap['postclk']=int(how[2]+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
  counts['on']=False
  ret=z.MAIN+(len(z.parts()[-1][1])-6)//2
  if r.state.call_stack and r.state.call_stack[-1]==ret:r.state.call_stack[-1]=0x1C9FDB
  how=fx.run(r,400000,fx.Fixups(),stop_at=[0x1C9FDB])
  assert how[0]=='stop',how
  post=struct.pack('<64I',*(w(z.MIX_BUF+4*i) for i in range(64)))
  tap['after_dac']=lab.hashlib.sha256(post).hexdigest()
  tap['peak_out']=max(map(abs,struct.unpack('<64f',post)))
  dac=[((w(0x2c0478+(idx<<8)+8*j+4*k)^0x80000000)-0x80000000)/2147483648 for k in (0,1) for j in range(32)]
  tap['err']=max(abs(x-y) for x,y in zip(dac,struct.unpack('<64f',post)))
  assert tap['err']<1e-4,tap['err']
  assert math.isfinite(tap['peak_in']) and tap['peak_in']>.1
  if variant in ('live','combo'):assert tap['peak_out']>0 and before!=post
  tap['speed']=w(z.SPEED)
  if variant=='post':assert before==post
  if variant=='stop':assert tap['peak_out']==0,tap['peak_out']
  total+=tap['postclk']
 if variant=='detail':
  def block(addr,k):
   return struct.pack('<%dI'%k,*(w(addr+i*4) for i in range(k)))
  tap['after']=[lab.hashlib.sha256(block(w(PP.BUFFERS+4*t),32)).hexdigest() for t in range(n)]
  tap['dac']=block(0x2c0478,128).hex()
  tap['tdm']=block(0x2c08e8,1024).hex()
 after+=max(0,total-((w(G.MARK)-base)&0xffffffff))
 weights=[w(L.mnm.scratch+PP.MNM_COSTS_OFF+4*t) for t in range(n)]
 if rev in ('76','77'):
  assert tap['route']==[PP.MACHINE_TYPE if ty in PP.MNM_TYPES else ty for ty in types],tap
  assert tap.setdefault('fm_slots',[])==[i for i,ty in enumerate(types) if ty==0],tap
  tap['first']=ticks[0] if ticks else None
 if not tap:
  assert max(types)<5
  capture(r);counts['on']=False
 assert len(ticks)>=2*len(rendered)
 for t in range(n):
  if not all(map(math.isfinite,m2.floats(r.state,w(PP.BUFFERS+4*t),32))):
   assert types[t]<4,(b,t)
   tap.setdefault('stock_nonfinite_post',[]).append(t)
 row=dict(b=b,types=types,trigger=any(trig(b,t) for t in range(n)),weights=weights,cycles=total,
          load=round(total/ec.P*100,3),skips=w(G.SKIPS),mask=w(G.SKIPMASK),limit=w(G.LIMIT),
          measured=rendered,nonzero=[i for i,x in enumerate(tap['peak']) if x and x>0],**tap)
 print(json.dumps(row),flush=True)
 state=r
undo()
print('DONE',flush=True)
