"""Digikit memory model. Frame from unpack through mix plus post. No transport."""
import sys
from pathlib import Path
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'hw94'))
import hw21_weights,op4_image,op4_dsp
from frame94 import *
import drum_layout as dr
from engine import LAST,COUNT,DIR,RAM,TPC,RPC,SM
ret=int((out/'ret').read_text(),16)
import frame94,inspect
from release107 import CANDIDATE
src=inspect.getsource(frame94.init);src=src[:src.index(" pkg=")]+" pkg=CANDIDATE"+src[src.index("\n data=pkg.read_bytes"):]
exec(src,globals())
assert load(CANDIDATE.read_bytes()).container.find(7).unpack()==(out/'cf/op4.bin').read_bytes()
initr,common=init('107')
dk=m.m1.Digikit(Path('../emulator/digikit-6f812e9'))
mem=m.Image(dk,(out/'cf/op4.bin').read_bytes())
initr.data=mem.memory
initr.state=dataclasses.replace(initr.state,concrete=mem.memory)
base={int(k):int(v) for k,v in json.loads(Path('../builds/HW92/checks/initial.json').read_text())['14'].items()}
top=reg(initr,'I7')
counts,undo=m._count_memory()
def run(n,kind):
 state=clone(initr)
 if kind=='bare':param=[64,64,64,127,64,65,0,0]
 else:param=[60.75,63,93,99,71.5,62,64,127]
 if kind=='short':param[4]=127
 if kind!='empty':
  wr(state,COUNT,2)
  for a in range(2):
   wr(state,DIR+a*4,1 if kind=='short' and a else 1024)
   for j in range(1024):savef(state,RAM+0x100000*a+4*j,math.sin((j+6*a)*.21)*.2)
 for b in range(3):
  f=FR.init_frame(common,4);f.put(216,14400);f.put(2648,4400)
  for t in range(n):
   f.header(FR.MACHINE,t,15);f.header(FR.LEVEL,t,100<<8);f.header(FR.NOTE,t,60<<8);f.header(52,t,100<<8)
   f.sound(t,base);f.param(t,65,0);f.param(t,90,110<<8)
   for k,v in zip(dr.slots[:8],param):f.param(t,k,round(v*256))
   if b==1:f.trigger(t,masks=(34,38,40))
  r=m4.unpack_call(state,f.to_bytes(),i7=top);wr(r,top+4,0x2c49d0)
  if kind=='rx':
   vals=[0x6a71,b+1,2,2000,0,248*b,0]+[1200]*248
   vals.append((0x1d0f+sum(vals))&65535)
   for a in range(2):
    for j,u in enumerate(vals):wr(r,SM.TDM_RX+a*2048+4*(16*(j//8)+8+(j%8)),u|0xa50000)
  start=[];spent=[];dmem=[]
  def time(x):
   return int(getattr(x,'steps_n',0)+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR']))
  def enter(x):start.append((time(x),counts['DDR']))
  def exit_(x):spent.append(time(x)-start[-1][0]);dmem.append(counts['DDR']-start[-1][1])
  def nocost(fn):
   def do(x):
    counts['on']=False;fn(x);counts['on']=True
   return do
  fix=m.fixups({TPC:enter,ret:exit_,0x1c22dd:nocost(abi_guard(top)),**{pc:nocost(fn)for pc,fn in route_fixes().items()}})
  counts.update(on=True,L1=0,L2=0,DDR=0)
  st=fx.run(r,8000000,fix);counts['on']=False
  assert st[0]=='halt' and st[1].pc_sw==m4.UNPACK_RETURN,str(st[0])
  cut=rd(r,G.SKIPMASK)
  clock=st[2]+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR'])
  state=r
  r=state.fresh_call(POST,regs={'R4':0x2c0478+((rd(r,0x268a38)&1)<<8),'R13':4})
  counts.update(on=True,L1=0,L2=0,DDR=0)
  how=fx.run(r,400000,fix,[0x1c9fdb])
  counts['on']=False
  assert how[1]==0x1c9fdb
  clock+=how[2]+ec.MEM_SCALE*(4*counts['L2']+10*counts['DDR'])
  print(json.dumps(dict(n=n,case=kind,block=b,cycles=round(clock),load=round(100*clock/ec.P,2),skip=cut,voiced=len(spent),max=max(spent or [0]),ddr=max(dmem or [0]),received=rd(r,LAST))),flush=True)
  if kind=="rx":assert rd(r,LAST)==b+1
  assert not cut and (not b or len(spent)==n)
  if b and n and kind!='empty':assert min(dmem)>=64
for case in sys.argv[1:]:
 n,kind=case.split(':');run(int(n),kind)
undo()
print('PASS')
