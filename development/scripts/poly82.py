"""HW81 to HW87. Run the DSP payload. Usage: poly82.py revision scene voices blocks."""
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
assert rev in ('81','82','83','84','85','86','87') and 1<=n<=16
reserve=None
if rev=='85':
 reserve=int(sys.argv[sys.argv.index('--reserve')+1]) if '--reserve' in sys.argv else 12500
 assert __debug__ and 0<=reserve<=25000
elif '--reserve' in sys.argv:raise ValueError('reserve trials require HW85')
peak_bps=None
if rev=='84':
 peak_bps=int(sys.argv[sys.argv.index('--peak-bps')+1]) if '--peak-bps' in sys.argv else 12500
 assert __debug__ and 10000<=peak_bps<=15000
elif '--peak-bps' in sys.argv:raise ValueError('peak trials require HW84')
trial=None
if '--last-bps' in sys.argv:
 # Emulator only. Keep the original program and instruction timing.
 trial=int(sys.argv[sys.argv.index('--last-bps')+1])
 assert __debug__ and rev=='83' and 10000<=trial<=15000
pkg=Path(f'../builds/OP4-HW{rev}-candidate.syx' if rev!='74' else '../builds/HW74/DN2-HW74-OS1.11.syx')
if rev in ('86','87'):
 if rev=='87':from verify87 import SHA
 else:from verify86 import SHA
 peak_bps=11250
 reserve=10000
 assert lab.hashlib.sha256(pkg.read_bytes()).hexdigest()==SHA
elif rev=='85':
 from verify85 import SHA
 peak_bps=11250
 assert lab.hashlib.sha256(pkg.read_bytes()).hexdigest()==SHA
elif peak_bps is not None:
 from verify84 import SHA
 assert lab.hashlib.sha256(pkg.read_bytes()).hexdigest()==SHA
if trial is not None:
 assert lab.hashlib.sha256(pkg.read_bytes()).hexdigest()=='28eea8b36c4fe322d13cc8b58692fa66a216333c414652d67a6ca52790ad08a5'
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
groups['kit']=[7]*12+[14,11,12,13]
groups['route']=[12,13,14,0]
groups['compare']=[13,14]
groups['kickfirst']=[14,13]
groups['wtctrl']=[5,6,7,8,9,10,11,12,11,12]+[1]*6
from patches82 import dense
kind,_,variant=scene.partition('-')
trigger_at_start=rev in ('86','87') and variant.endswith('_start')
if trigger_at_start:variant=variant[:-6]
if rev=='87':
 groups['exact']=[14,12,11,9]+[7]*3+[6]*9
if rev in ('86','87'):
 for ops in (4,8,12):
  groups['pair'+str(ops)]=[6]*ops+[7]*(16-ops)
 groups['alt']=[6,7]*8
 groups['back']=[7]*8+[6]*8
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
 if rev=='81':cfsrc=cfsrc.replace('../benchmarks/op4/hw41/env.json','../backups/pre-hw82/env.json')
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
 if trigger_at_start:return b in (0,4,8,12)
 if variant=='switch':return b in (1,3,7,10)
 return (b==1+t//4 or b==6) if variant=='roll' else b in (1,5,9,13)
def frame(b):
 if variant=='switch':
  # A single voice leaves WEST on a retrigger beside other active voices.
  types[-1]=10 if b<3 or 7<=b<10 else int(kind)
 f=FR.init_frame(sound,4)
 for t,ty in enumerate(types):
  f.header(FR.MACHINE,t,ty)
  f.header(FR.NOTE,t,notes[t%len(notes)]<<8)
  f.header(52,t,100<<8)
  f.sound(t,defaults[ty] if ty>=5 else machines[ty])
  f.param(t,90,110<<8)
  if trig(b,t):f.trigger(t)
  if variant=='dense' or (rev in ('86','87') and variant=='late' and b>=5):
   for s,x in dense(ty,b,t).items():f.param(t,s,x)
  timbre=('tonal' if ty==6 else 'move') if variant in ('play','matched') else variant
  if (trial is not None or peak_bps is not None) and timbre in ('serial','tonal','burst','edge'):
   # A four-operator stack, fixed feedback, operator filters and
   # increasing ratios. Use the same values in all multiplier runs.
   assert ty==6
   waves={'serial':[0]*4,'tonal':[0,1,2,3],'burst':[0,9,9,9],'edge':[4,9,9,9]}[timbre]
   values=[0,68,3,0,64,100,64,1]+[x for f0 in (3,7,11,15) for x in (0,f0,64,94,0,0,1,100)]
   values+=waves+[27,96,100,20]
   for j,parameter in enumerate(params):f.param(t,parameter[0],packed(j,values))
  if timbre in ('move','switch') and ty==7:
   import wave_layout as wave
   # Reverse the two groups without altering the per-voice motion.
   i=t+8 if scene=='back-matched' else t
   for j,k in [(0,(17*b+7*i)%128),(1,(31*b)%128),(4,(19*i+7*b)%128),(6,[0,32,96,127][i%4]),(16,b%4)]:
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
 # Same simulated block clock inputs as hw50_timed, no changes to skip mask.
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
if rev in ('83','84','85','86','87') or (rev=='82' and '--guard-trace' in sys.argv):
 # Before MAX(idle_floor, peak). This probe is for the shared HW82/83
 # executable only. Reads must not contribute to simulated memory latency.
 ref=bytearray(Path('../backups/pre-hw83/op4-code.bin').read_bytes())
 if rev in ('84','85'):
  assert ref[8179]==0xff
  ref[8179]=0xfe
 if rev=='85':
  for j in (8353,8593,64449):
   assert ref[j]==0xfe
   ref[j]=0xfd
  # Override only the P/8 operand immediately before subtraction.
  # The earlier P/8 in the outlier filter must remain unchanged.
  assert ref[2*0xf05:2*0xf0b]==bytes.fromhex('0078bdfdabc13e020078bdfe')
  def reserve_operand(r):
   p=m2.word_reg(r,'R13')
   tail=m2.word_reg(r,'R8')
   assert p==ec.P and m2.word_reg(r,'R10')==p-tail
   assert m2.word_reg(r,'R11')==p//8 and 'tail_clock' not in tap
   tap['tail_clock']=tail
   if reserve!=12500:
    r.state.uregs[fx.UREG_CODES['R11']]=fx.Const(p*reserve//100000)
  assert 0xbe0f07 not in hooks
  hooks[0xbe0f07]=reserve_operand
 if rev in ('86','87'):
  # Observe the actual instruction result. No emulator substitutions in HW86.
  ref=Path('../benchmarks/op4/op4-code.bin' if rev=='87' else '../backups/pre-hw87/op4-code.bin').read_bytes()
  loc=0xf09 if rev=='87' else 0xf05
  assert ref[2*loc:2*loc+20]==bytes.fromhex('00008d01dcab0c0fcc3dcdccbccf8c01b0dbabc1')
  def observe_reserve(r):
   p=m2.word_reg(r,'R13')
   tail=m2.word_reg(r,'R8')
   assert p==ec.P and m2.word_reg(r,'R10')==p-tail
   assert m2.word_reg(r,'R11')==p//10 and 'tail_clock' not in tap
   tap['tail_clock']=tail
  operand_pc=0xbe0000+loc+9
  assert operand_pc not in hooks
  hooks[operand_pc]=observe_reserve
 assert new.startswith(ref)
 if peak_bps is not None:
  # After each R13 = R10 >> 2 and before R10 += R13. Leave the
  # comparison with the short record, change costs and retry decay intact.
  opcode=bytes.fromhex('0078dafdadc0' if rev in ('85','86','87') else '0078dafeadc0')
  sites84=[dsp.PERC_SW+i//2+2 for i in range(0,len(ref),2) if ref[i:i+6]==opcode]
  assert sites84==([0xbe1069,0xbe10e1,0xbe7df9] if rev=='87' else [0xbe1058,0xbe10d0,0xbe7de8] if rev=='86' else [0xbe1051,0xbe10c9,0xbe7de1])
  def scale_peak(r,site):
   counts['on']=False
   raw=m2.word_reg(r,'R10')
   assert m2.word_reg(r,'R13')==raw//(8 if rev in ('85','86','87') else 4)
   slot=w(layout.C['t'])
   if site==0:
    record=w(PP.MNM_SCRATCH+PP.GKEYS_OFF+G.RECS_OFF+4*slot)
    assert raw==w(PP.MNM_SCRATCH+PP.GPEAKS_OFF+4*slot)
    extra=0
   else:
    record=0;extra=m2.word_reg(r,'R11')
    assert extra in (G.CHANGE_COST,G.RESET_COST)
   tap.setdefault('peak_inputs',[]).append([slot,site,raw,record,extra])
   if rev=='84' and peak_bps!=12500:
    r.state.uregs[fx.UREG_CODES['R13']]=fx.Const(raw*(peak_bps-10000)//10000)
   counts['on']=True
  for idx,pc in enumerate(sites84):
   assert pc not in hooks
   hooks[pc]=lambda r,idx=idx:scale_peak(r,idx)
 def observe_guard(r):
  counts['on']=False
  elapsed,last,peak=[m2.word_reg(r,'R'+str(reg)) for reg in (8,9,10)]
  slot=w(layout.C['t'])
  left=w(G.LIMIT_PERC)-elapsed
  raw=w(G.COST_PERC+slot*4)
  assert last==(raw*5//4 if rev in ('84','85','86','87') else raw*3//2) and elapsed==(ticks[-1]&0xffffffff)
  if peak_bps is not None:
   tap['peak_bps']=peak_bps
   tap.setdefault('raw_last',[]).append(raw)
   key=w(PP.MNM_SCRATCH+PP.GKEYS_OFF+slot*4)
   if key&G.PENDING and (key&0xffff)==w(PP.MNM_SCRATCH+PP.GKEY_NOW_OFF):
    tap.setdefault('pending_guard',[]).append(slot)
   else:
    check,site,seed,record,extra=tap['peak_inputs'][-1]
    assert check==slot and site in (0,1)
    assert peak==max(record,seed*peak_bps//10000+extra),(slot,site,seed,record,extra,peak)
  if trial is not None:
   tap['last_bps']=trial
   tap.setdefault('raw_last',[]).append(raw)
   if trial!=15000:
    last=raw*trial//10000
    r.state.uregs[fx.UREG_CODES['R9']]=fx.Const(last)
  pred=max(last,peak,G.PERC_IDLE_FLOOR)
  tap.setdefault('guard_trace',[]).append([slot,elapsed,last,peak,pred,left,int(pred>left)])
  counts['on']=True
 hooks[0xbe10e3 if rev=='87' else 0xbe10d2 if rev=='86' else 0xbe10cb]=observe_guard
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
 if rev in ('81','82','83','84','85','86','87'):
  import live77_dsp as z
  tap['perf']=[w(z.BRAKE),w(z.SPEED),w(z.WPOS),w(z.ACTIVE),sum(w(z.COLOUR+4*j)!=0 for j in range(16))]
 if variant in ('post','live','stop','cross','combo'):
  assert rev in ('81','82','83','84','85','86','87')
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
 if trial is not None or peak_bps is not None:
  if rev in ('85','86','87'):
   tap['reserve']=reserve
   p=ec.P
   cap=p//2+p//16+p//32+p//128
   assert w(G.LIMIT_PERC)==w(G.LIMIT)
   if 'tail_clock' in tap:
    expected=min(cap,max(p-p*reserve//100000-tap['tail_clock'],p//4))
    if rev=='87' and not tap['tail_clock']:
     expected=min(288000,p-p//10-312000)
    assert w(G.LIMIT)==expected,(b,w(G.LIMIT),expected,tap['tail_clock'])
   else:
    assert b==0
  ran=[g[0] for g in tap['guard_trace'] if not g[-1]]
  assert ran==[slot for slot,cost,rest in rendered]
  assert len(tap['guard_trace'])==n
  tap['period']=ec.P
  tap['last_end']=max(g[1]+cost for g,(_,cost,_) in zip((g for g in tap['guard_trace'] if not g[-1]),rendered))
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
