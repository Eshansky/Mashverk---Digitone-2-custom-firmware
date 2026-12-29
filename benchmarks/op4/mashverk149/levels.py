from smoke import Run, frame,e,G,np
from dnfw.perc import program as Pr
from pathlib import Path
import peq70,sys,types
p=Path(__file__).resolve().parent
sigs=[]
# Three steady signals in the same digital domain. A 100 Hz saw and a 200 Hz sine.
t=np.arange(32*300)/48000
sigs=[np.sin(2*np.pi*200*t),2*(t*100%1)-1,np.random.default_rng(23).uniform(-1,1,len(t))]
def test(fw,k,knobs,amp=.25):
 z=Run(fw);y=[];hits=0;armed=False
 import lpg_dsp as l;wp,ep=l.SW,0xbda195
 def tap(s,ins):
  nonlocal hits,armed
  if s.pc==wp:
   a=s.mem.r(Pr.BUFFERS);assert a
   hits+=1;armed=True
   for i,v in enumerate(src[(hits-1)*32:hits*32]):s.mem.w(a+i*4,int(v))
  elif s.pc==ep and armed:
   a=s.mem.r(Pr.BUFFERS);y.extend(e.as_float([s.mem.r(a+i*4)for i in range(32)]));armed=False
 z.s.on_insn=tap;z.s.on_insn_pcs={wp,ep}
 pars=knobs+[64,0,0,127,100,72,1,0,127,0,0]
 if k==7:
  for sl,d in zip(peq70.slots,peq70.defaults):pars[sl-66]=d
 x=np.concatenate([s[:96*32] for s in sigs])*amp
 src=np.asarray(x,dtype=np.float32).view('u4')
 for j in range(288):
  z.go(frame(j if j<100 else 100,0,k,pars=pars))
  assert not z.r(G.SKIPMASK)
 assert 284<=hits<=288 and np.isfinite(y).all(),hits
 def rms(a):return np.mean(np.square(a,dtype='d'))**.5
 return [round(float(20*np.log10((rms(y[j:j+1440])+1.e-12)/rms(x[j:j+1440]))),2) for j in [1440,4512,7584]],round(max(map(abs,y)),5)
if __name__=='__main__':
 fw=types.ModuleType('image');fw.p=p.parent/sys.argv[1];fw.dsp=(fw.p/'final7.bin').read_bytes()
 print('image',fw.p,'sine saw noise dB, peak')
 for k,param in [(7,[0,0,0]),(6,[32,127,0]),(6,[32,80,0]),(8,[64,46,70]),(9,[37,56,80]),(10,[44,72,86]),(10,[0,127,0]),(10,[0,127,86]),(10,[0,127,127]),(8,[64,46,127]),(9,[37,56,127])]:
  print(k,param,*test(fw,k,param),flush=True)
