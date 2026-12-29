from bridge import *
import wave
base=sf.swap16((W.parent/"insert105/app-frames.bin").read_bytes()[-2688:])
from dnfw.perc import guard as G
def stereo(m):
 return as_float(allout(m)[2]).reshape(2,32).T
def regression():
 x=new()
 old=load(Path('../builds/HW105/DN2-HW105-OS1.11.syx').read_bytes())
 y=sf.Frame(sf.image_from_sec7(old.container.find(7).unpack()),W.parent/'insert105/c-105-main.snap.gz',cls=simc.CSim)
 for b in range(96):
  frame0=make(b%24,types,0)
  frame0.data[2554:]=base[2554:]
  if b>=48:
   for j in range(16):
    if j&1:frame0.param(j,65,0xff00|((j*7+45)%127))
  data=frame0.to_bytes()
  y.block(data);x.block(data)
  ya=allout(y);xa=allout(x)
  assert ya[1:]==xa[1:],(b,[t for t in range(16)if ya[1][t]!=xa[1][t]],ya[2]==xa[2])
 print('96 mixed frames HW105 vs HW107, 10 custom and 4 stock machines, with and without shift. Voice buffers and MAIN bit-exact PASS')
def reference():
 m=new();pk=0.
 for b in range(750):
  f=frame(b,trig=b==1)
  f.header(FR.MACHINE,0,0);f.sound(0,stock[0])
  f.data[2554:]=base[2554:]
  m.block(f.to_bytes());pk=max(pk,float(np.max(abs(stereo(m)))))
 print('FM TONE peak on same master',pk)
 assert pk>0.
 return pk
def mix():
 pk=reference()
 g=init();m=new();m.block(frame(0).to_bytes())
 a=transfer(g,m.s,orig(),'bass')
 v=transfer(g,m.s,fixture(64+len((W.parent/'twin106-ram/cf-received-1.pcm').read_bytes()))[:64]+(W.parent/'twin106-ram/cf-received-1.pcm').read_bytes(),'vinyl')
 z=[]
 for b in range(4500):
  idx=b//1500
  pars=[64,64 if idx!=1 else 63,64 if idx!=2 else 46,127,64,65,[0,0,32][idx],0]
  f=frame(b,pars,trig=b%1500==0)
  f.data[2554:]=base[2554:]
  m.block(f.to_bytes())
  z.append(stereo(m))
  assert m.s.mem.r(G.SKIPMASK)==0
 data=np.concatenate(z)
 print('MAIN peaks',np.max(abs(data),axis=0),'RMS by section',np.mean(data.reshape(3,-1)**2,axis=1)**.5)
 levels=np.mean(data.reshape(3,-1)**2,axis=1)**.5
 assert np.isfinite(data).all() and min(levels)>pk*.015
 print('TWIN peak vs stock single voice dB',float(20*np.log10(np.max(abs(data))/pk)))
 # Common listening gain only on the exported comparison, 5 ms fades at edit points.
 data*=.7071/np.max(abs(data))
 for section in data.reshape(3,48000,2):
  section[:240]*=np.linspace(0,1,240)[:,None]
  section[-240:]*=np.linspace(1,0,240)[:,None]
 with wave.open(str(W/'TWIN-MAIN.wav'),'wb') as f:
  f.setsampwidth(2);f.setnchannels(2);f.setframerate(48000)
  f.writeframes(np.rint(np.clip(data,-1,32767/32768)*32768).astype('<i2').tobytes())
 print('MAIN output, 4500 blocks, no skip, nonzero finite stereo PASS')
if __name__=='__main__':
 regression();mix()
