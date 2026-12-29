"""Run the packed six-page image with emu_cushion's memory clock."""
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
rev=int(sys.argv[3]) if len(sys.argv)>3 else 20
image=(out/'op4.bin').read_bytes() if rev==41 else lab.load(next(Path('../builds/HW'+str(rev)).glob('*.syx')).read_bytes()).container.find(7).unpack()
if rev==41:assert len(image)>700000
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
L=live.layout().md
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
meter=(out/('hw41/meter.bin')).read_bytes()
clocks=[i for i in range(0,len(meter),2) if meter[i:i+4]==op]
assert len(clocks)==2,clocks
sites.extend((dsp.SMP_SW+i//2+2,'R8') for i in clocks)
print('clock offsets',found,flush=True)
assert len(set(found))==2
sites.extend((dsp.PERC_SW+i//2+2,'R8') for i in set(found))
counts,undo=m._count_memory()
notes=[60,64,67,71,74,77,81,84]
# OP-4, Machinedrum and FM Tone voice counts, in that slot order.
import wave_layout as wave
scenes={'flt101':(1,1,2),'ana8':(8,0,0),'anamix':(8,2,0),'cz8':(8,0,0),'czmix':(8,2,0),'chip8':(8,0,0),'chipmix':(8,2,0),'trx14':(7,4,0),'morph5':(5,0,0),'wave8':(8,0,0),'mixwave':(7,2,2),'lpg8':(8,0,0),'move8':(8,2,2),'four8':(8,2,2),'bass8':(8,2,1),'bass6':(6,2,1),'bass7':(7,2,1),'alg8':(8,2,2),'fm-only':(0,0,2),'md8':(8,2,0),'eight':(8,0,0),'mix8':(8,2,2),'mix5':(5,2,2),'full16':(8,4,4),
        'eight-switch':(8,0,0),'mix8-switch':(8,2,2),'mix6':(6,2,2),'mix7':(7,2,2)}
drums=['TRX-BD','TRX-SD','TRX-CH','TRX-CP']
bass=[36,43,48,55]
def run(n,mode,blocks):
 _,md,fm=scenes.get(mode,(n,0,0))
 total_slots=n+md+fm
 slots=list(range(total_slots))
 if mode.startswith("bass"):slots[-1]=15
 assert total_slots<=16
 switch=mode.endswith('switch')
 v=bytearray((out/'mac.bin').read_bytes())
 if mode in ('fm4','four8','move8'):
  v[0]=0;v[1]=100;v[2]=3
  for i in range(4):
   j=8*i+8
   v[j+3]=100;v[j+4]=0;v[j+5]=0;v[j+7]=100
 if mode in ('pink','pink-switch'):
  v[0]=7;v[40:44]=bytes([9]*4)
  for i in range(4):v[11+8*i]=80
 state=init
 rows=[];after=0
 top=m2.word_reg(init,'I7')
 def cycles(r):return int(r.steps_n+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
 for b in range(blocks):
  if mode=='move8':v[44:48]=bytes([25,100,39,85] if b<2 or b>=6 else [100,25,85,39])
  base=(b+1)*ec.P
  active=0 if switch and b<2 else n
  start=b in ((1,4,7,10) if mode=="repeat" else (1,22))
  f=m.base_frame(sound,machines,t0=6 if active else 4,trigger=start and active>0)
  for t in range(active):
   import west_layout,wave_layout,cz17_layout,chip_layout
   ty=[5,11,12,5,11,12,6,7,8,9,10,12,11,5,12,11][t] if mode=='drums' else int(sys.argv[7])
   if mode=='mixed':ty=5+(t+int(sys.argv[7]))%8
   f.header(FR.MACHINE,t,ty)
   f.header(FR.NOTE,t,notes[t%8]<<8)
   if start and t:f.trigger(t)
   import drum_layout as dr
   if ty==14:
    vep=dr.defaults[4].copy();vep[8]=t%4
    for i,slot in enumerate(dr.slots[:16]):f.param(t,slot,dr.kickraw(i,vep[i]))
   elif ty==13:
    vep=dr.defaults[3].copy();vep[1]=t%2
    f.header(52,t,(45+t*5)<<8)
    for i,slot in enumerate(dr.slots[:16]):f.param(t,slot,dr.epraw(i,vep[i]))
   elif ty in dr.types:
    for i,slot in enumerate(dr.slots[:dr.count(ty)]):f.param(t,slot,dr.raw(i,t%4 if mode=='models' and i==1 else dr.defaults[dr.types.index(ty)][i]))
   elif ty==6:
    for i,(slot,*_) in enumerate(params):f.param(t,slot,packed(i,v))
   else:
    layout=[wave_layout,chip_layout,cz17_layout,west_layout][ty-7]
    patch=layout.defaults.copy()
    if ty==10:patch[16:]=[0,0,64,3,0,1,11,120,127,18,64,4,80,1,12,110]
    if ty==7 and mode in ('shift','sweep','drums','busy','all'):
     patch[6]=[0,32,96,127][t%4]
     if mode in ('sweep','busy'):patch[6]=(b*31+t*13)%128
     if mode=='busy':patch[0]=(b*17+t*21)%128;patch[16]=1;patch[20]=127
    for i,slot in enumerate(layout.slots):f.param(t,slot,layout.raw(i,patch[i]))
  if active or mode=="fm-only":
   for j in range(md+fm):
    t=slots[n+j]
    typ,overrides=ec.words_of(ec.perc(drums[j])) if j<md else (0,machines[0])
    if mode=='flt101' and t==3:typ,overrides=1,machines[1]
    f.header(FR.MACHINE,t,typ)
    f.header(FR.NOTE,t,(60 if j<md else bass[j-md])<<8)
    f.sound(t,overrides)
    if typ==0 and (mode=='alg8' or mode.startswith('bass')):
     f.param(t,25,7<<8);f.param(t,35,8<<8);f.param(t,39,8<<8)
    if start:f.trigger(t)
  if mode=='flt101':
   for t in slots:
    f.header(FR.FILTER,t,6)
    for k,x in enumerate([0,60,45,95,0,0,30,50,35,1],66):f.param(t,k,x<<8)
  for t in slots:
   f.header(FR.FILTER,t,ft)
   for k,x in enumerate([kind,0 if ft==6 else 60,127,127 if ft==6 else 95,0,0,30,50,35,1],66):f.param(t,k,x<<8)
  r=m4.unpack_call(state,f.to_bytes(),i7=top)
  # Telemetry only, as in audit_reserve: sample mask per block.
  if mode in scenes:m2.poke(r.state,G.SKIPMASK,0)
  def w(a):return m2.word(r.state,a) or 0
  def entry(r):
   m2.poke(r.state,G.MARK0,base);m2.poke(r.state,G.AFTER,after)
  hooks={pc:(lambda r,reg=reg:r.state.uregs.__setitem__(fx.UREG_CODES[reg],fx.Const(base+cycles(r)))) for pc,reg in sites}
  hooks[dsp.PERC_SW]=entry
  tap={'bad_post':[],'bad_raw':[]}
  def observe(r):
   counts['on']=False
   ptrs=[w(PP.BUFFERS+4*t) for t in slots]
   tap['raw']=[]
   tap['mask']=w(G.SKIPMASK)
   for t,ptr in enumerate(ptrs):
    samples=m2.floats(r.state,ptr,32)
    if not all(map(math.isfinite,samples)):
     tap['bad_raw'].append(t)
     tap['raw'].append(None)
    else:tap['raw'].append(round(max(map(abs,samples)),7))
   tap['stock_note_cells']=[m2.floats(r.state,PP.NOTE_CELLS+t*4,1)[0] for t in slots]
   tap['pcm']=[lab.hashlib.sha256(struct.pack('<32I',*(w(ptr+4*j) for j in range(32)))).hexdigest() for ptr in ptrs]
   tap['ptrs']=ptrs
   counts['on']=True
  if mode=='flt101':
   import lpg_dsp as F
   def before101(r):
    tap['dry']=[m2.floats(r.state,w(PP.BUFFERS+t*4),32) for t in slots]
   def after101(r):
    observe(r)
    dry=tap.pop('dry')
    tap['bad_input']=[t for t in slots if not all(map(math.isfinite,dry[t]))]
    tap['env']=[m2.floats(r.state,F.STATE+128*t+16,1)[0] for t in slots]
    tap['diff']=[max(abs((x if math.isfinite(x) else 0)-y) for x,y in zip(dry[t],m2.floats(r.state,w(PP.BUFFERS+t*4),32))) for t in slots]
   if rev>=20:hooks[F.SW]=before101
   hooks[dsp.SMP_SW]=after101
  else:hooks[dsp.SMP_SW]=observe
  import lpg_dsp as F
  def before(r):
   tap['before']=cycles(r)
   tap['dry']=[m2.floats(r.state,w(PP.BUFFERS+t*4),32) for t in slots]
  def end(r):
   tap['flt']=cycles(r)-tap['before']
   observe(r)
  def amp(r):
   tap['amp']=cycles(r)
   tap['diff']=[round(max(abs(x-y) for x,y in zip(tap['dry'][t],m2.floats(r.state,w(PP.BUFFERS+t*4),32))),6) for t in slots]
  if rev>=20:hooks[F.SW]=before
  hooks[dsp.SMP_SW]=end if rev>=20 else lambda r:(before(r),end(r))
  hooks[m.m3.AMP_STAGE]=amp
  # MARK0 is absolute. Relative ticks alone make elapsed time negative.
  def tick(r):
   ticks.append(cycles(r))
   r.state.uregs[fx.UREG_CODES['R8']]=fx.Const(base+ticks[-1])
  ticks=[]
  for i in set(found):hooks[dsp.PERC_SW+i//2+2]=tick
  fix=m.fixups(hooks)
  counts.update(on=True,L1=0,L2=0,DDR=0)
  result=fx.run(r,8000000,fix)
  counts['on']=False
  assert result[0]=='halt' and result[1].pc_sw==m4.UNPACK_RETURN,result
  total=int(result[2]+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
  after+=max(0,total-((w(G.MARK)-base)&0xffffffff))
  peaks=[]
  for t in slots:
   ptr=w(PP.BUFFERS+4*t)
   vals=[struct.unpack('<f',struct.pack('<I',w(ptr+4*j)))[0] for j in range(32)]
   if not all(map(math.isfinite,vals)):
    tap['bad_post'].append(t)
    peaks.append(None)
   else:peaks.append(round(max(map(abs,vals)),7))
  if not fm:assert not tap['bad_post'] and not tap['bad_raw']
  tap['dry']=lab.hashlib.sha256(str(tap['dry']).encode()).hexdigest()
  tap['voice']=[] if tap['mask'] else [y-x for x,y in zip(ticks[::2],ticks[1::2])]
  row=dict(n=n,mode=mode,b=b,trigger=start and bool(total_slots),steps=result[2],L2=counts['L2'],DDR=counts['DDR'],cycles=total,load=round(100*total/ec.P,3),skips=w(G.SKIPS),limit=w(G.LIMIT),cost=[w(G.COST_PERC+t*4) for t in slots],peaks=peaks,**tap)
  if mode in scenes:
   row.update(slots=slots,md=md,fm=fm,skipped=[t for t in range(16) if tap['mask']&(1<<t)])
   assert len(row['skipped'])==row['skips']-(rows[-1]['skips'] if rows else 0)
  print(json.dumps({k:x for k,x in row.items() if k not in ('ptrs','peaks')}),flush=True);rows.append(row)
  state=r
 return rows

ft,kind=map(int,sys.argv[1:3])
run(int(sys.argv[4]),sys.argv[5] if len(sys.argv)>5 else 'compare',int(sys.argv[6]) if len(sys.argv)>6 else 5)
undo()
