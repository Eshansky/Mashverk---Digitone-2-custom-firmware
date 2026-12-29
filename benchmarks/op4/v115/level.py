import sys
from pathlib import Path
path=Path(__file__).resolve().parent
if 'base' in sys.argv:sys.path.insert(0,str(path.parent/'twin111'))
from bridge import *
from dnfw.perc import guard as G
print('candidate',hashlib.sha256(CANDIDATE.read_bytes()).hexdigest())
def db(x):
 return round(float(20*np.log10(max(1e-10,x))),2)
def peaks(x):return db(abs(x).max()),db(np.sqrt(np.mean(x**2)))
def run():
 import bankemu as em
 d=em.Disk();em.mark(d);g=em.Emu(d,real=True);assert g.boot()[:2]==(4,2)
 m=new();s=m.s
 def transfer(g,s,x,name):
  em.upload(g,x,b'/'+name.encode()+bytes(1))
  ptr=g.symbols["dirty109"]
  for i in range(200):
   if g.rd(ptr)|g.rd(ptr+4):sync(g,s,i&1)
   else:break
  else:raise AssertionError('TDM')
  return np.frombuffer(x[64:],dtype=">i2").astype("f")/32768
 N=32*160
 x=np.arange(N)
 a0=np.rint(np.sin(2*np.pi*x/48)*32767).astype('>i2')
 b0=np.rint(np.sin(2*np.pi*x/32)*32767).astype('>i2')
 types=[15,15,15,15,15,15,0,1,3,14,11,12]
 pars=[[64,64,64,127,64,t,k,0]for t,k in [(65,0),(65,127),(65,64),(64,64),(70,64),(65,32)]]
 def make0(on):
  f=frame(1,pars,len(pars),trig=on)
  for t,ty in enumerate(types):
   if ty!=15:
    f.header(FR.MACHINE,t,ty);f.header(FR.FILTER,t,0);f.header(FR.NOTE,t,60<<8);f.header(52,t,100<<8);f.header(FR.LEVEL,t,100<<8)
    f.sound(t,custom[ty] if ty>=5 else stock[ty])
    if on:f.trigger(t,masks=(34,38,40))
   for k,v in {66:0,67:127,68:0,69:64,76:0,77:127,81:0,82:127,83:32,84:96,85:24,86:0,87:0,88:0,89:64,90:100,91:1,92:1,98:0}.items():f.param(t,k,v<<8)
  return f.to_bytes()
 no,yes=make0(False),make0(True);m.block(no)
 a=transfer(g,s,fixture(64+N*2)[:64]+a0.tobytes(),'probe1')
 b=transfer(g,s,fixture(64+N*2)[:64]+b0.tobytes(),'probe2')
 print('dry input',peaks(a),peaks(b))
 vis,out=monitor(m)
 raw=[];final=[];cost=[]
 for i in range(N//32):
  vis.clear();out.clear()
  cost.append(m.block(yes if i==0 else no))
  assert not s.mem.r(G.SKIPMASK)
  assert [v[1] for v in vis]==list(range(6))
  raw.append([r[1]for r in out])
  final.append([as_float(v)for v in allout(m)[1][:len(types)]])
 raw=np.hstack(raw);final=np.hstack(final)
 for k,kind in enumerate(['solo A','solo B','2 different','same','A + empty','mix32','FM','WT','SW','KICK','SNARE','METAL']):
  print(kind,'raw',peaks(raw[k])if k<6 else '', 'track',peaks(final[k]),flush=True)
 print('cost',max(cost),min(cost),np.median(cost))
 np.savez(path/('old.npz'if 'base'in sys.argv else 'new.npz'),raw=raw,final=final,cost=cost)
 assert np.all(np.isfinite(final))
 print('PASS')
run()
