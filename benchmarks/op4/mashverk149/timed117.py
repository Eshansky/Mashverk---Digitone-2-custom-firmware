"""HW116/117 calibration. Run unmodified DSP, advancing EMUCLK on a timed bus model."""
from compare116 import *
import candidate116 as hw116
from dnfw.perc import program as PP
from pathlib import Path
p=Path(__file__).resolve().parent
d=p/'meter';d.mkdir(exist_ok=True)
# Build a separate interpreter with a clock for the simulated DDR/L2 accesses.
# Only the read of EMUCLK changes. Timestamps are logged in the host.
src=Path(cm.SRC).read_text()
clock='''static uint32_t stamp[256][2],calls;
static int64_t offset117;
void begin117(int64_t off) {clear114();calls=0;offset117=off;}
uint32_t trace117(int i,int c){return i<0?calls:stamp[i][c];}
static u32 emu117(Sim *s){
 u32 t=(u32)(s->icount+offset117+counts114[4]*9+counts114[5]*18/5);
 if(calls<256){stamp[calls][0]=(u32)s->pc;stamp[calls++][1]=t;}
 return t;
}
'''
ref='static u32 get_ureg(Sim *s, int u, PE *pe) {'
assert src.count(ref)==1
src=src.replace(ref,clock+ref).replace('case 9: return (u32)(s->icount & M32);','case 9: return emu117(s);')
mod=Path(cm.__file__).read_text().replace('CDEF = """','CDEF = """\nvoid begin117(int64_t off);\nuint32_t trace117(int i,int c);')
for name,code117 in [('timed_core.py',mod),('simc_core.c',src)]:
 if not (d/name).exists() or (d/name).read_text()!=code117:(d/name).write_text(code117)
sys.path.insert(0,str(d));import timed_core as tc
P=666667
def trace():
 return [(tc.lib.trace117(i,0),tc.lib.trace117(i,1)) for i in range(tc.lib.trace117(-1,0))]
# The page cache in this interpreter keys on id(image). Keep both revisions
# alive, and forbid stale pages being inherited by freshly restored pairs.
_images={}
class Run:
 def __init__(self,fw=hw116):
  if fw not in _images:_images[fw]=e.sf.image_from_sec7(fw.dsp)
  tc._PAGES.clear()
  self.x=e.sf.Frame(_images[fw],fw.p/'final.snap.gz',cls=tc.CSim)
  self.s=self.x.s;self.mem=self.s.mem;self.r=self.mem.r
  from dnfw.waverider import dsp as dd
  assert [self.r(dd.GRAN_STATE_DM+0x700+t*4) for t in (16,17)]==([15000,17500] if fw==hw116 else [8519,7500] if fw.p.name in ("mashverk149","mashverk148","mashverk147","wt144","wt143f","wt142","wt141s") else [8519,7348])
  self.j=0;self.after=0
 def go(self,pkt):
  self.j+=1; start=P*self.j
  self.mem.w(G.AFTER,self.after&0xffffffff)
  tc.lib.begin117(start-self.s.icount)
  n=self.x.block(pkt)
  cost=n+9*tc.lib.hits114(4)+18*tc.lib.hits114(5)//5
  mark=(self.r(G.MARK)-start)&0xffffffff
  assert mark<cost and cost<P and not self.s.pcstk and not self.s.loopstk
  self.after+=cost-mark
  if self.j>1:assert abs(self.r(G.PERIOD)-P)<5000,self.r(G.PERIOD)
  return cost
if __name__=='__main__':
 x=Run()
 for j in range(6):
  c=x.go(packet(16,j,4,fx=default));print(j,c,'mark0/mark',x.r(G.MARK0),x.r(G.MARK),'limit',x.r(G.LIMIT),'tail',x.r(G.TAIL),'period',x.r(G.PERIOD),'costs',[x.r(G.COST_PERC+t*4) for t in range(4)],'skips',x.r(G.SKIPS),'mcost',x.r(e.C['mcost']))
  if j==0:print([(hex(a),b-P)for a,b in trace()])
def measure(x):
 tr=trace();a=[t for ip,t in tr if ip==0xbe1037];b=[t for ip,t in tr if ip==0xbe8554]
 assert len(a)==len(b),(tr,x.r(G.SKIPS))
 costs=[(v-u)&0xffffffff for u,v in zip(a,b)]
 assert not x.r(G.BLOWN_COUNT)
 return costs
def scene(t,j,n,case,disp,first=1):
 f=e.frame(j,n=n,trig=False)
 for lane in range(n):
  k=t if type(t)==int else t[lane]
  f.header(FR.MACHINE,lane,k); f.header(FR.LEVEL,lane,76<<8)
  v=list(init[k-16])
  note=48+lane*3
  step=(j*23+13*lane)
  retrig=j==first
  if case=='dense':
   if k==16:v[4:8]=[127,126,98,91];v[8:12]=[64]*4;v[12:]=[127]*4
   else:v[3]=0;v[4]=64;v[7:]=[127]*9
   note=[39,59,80,92,100,116][(j//6+lane)%6]
   retrig|=j>first and j%6==0
  if case=='motion':
   v=[(step*(i*13+1)+i*33)%128 for i in range(16)]
   v[0]=(step*27%32513)/256
   note=[0,12,35,65,80,109,127][(j//5+lane)%7]; retrig|=j>first and (j+lane)%5==0
  if case=='swap':
   k=16+(((j//3)+lane)%2);v=list(init[k-16]);retrig|=j>first and j%3==0
   f.header(FR.MACHINE,lane,k)
   if k==16:v[4:8]=[126]*4
  if case=='roll':retrig=(j==first+lane//2 or (j>first+8 and j%13==0))
  if case=='morph' and k==16:v[4:8]=[7,56,105,121]
  if case=='sparse' and k==17:v[8:]=[127,0,42,0,0,0,0,0]
  f.header(FR.NOTE,lane,note<<8)
  if retrig:f.trigger(lane,masks=(34,38,40))
  for idx,q in zip(e.dr.slots[:16],v):f.param(lane,idx,round(q*256))
  if disp:
   ix=(j+7)%8
   fx=default if case!='motion' else [((j//8+lane)*23+i*41)%128 for i in range(7)]+[127]
   f.put(298+146*lane,0x5000|((j%8)<<9)|fx[ix])
 return setup(f,j).to_bytes()
