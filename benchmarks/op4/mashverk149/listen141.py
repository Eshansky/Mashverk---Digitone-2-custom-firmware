"""Dry validation audio from the actual SHARC, one test note. No external source."""
from phase141 import *
import wave
def segment(t,mode,length=2400):
 x=setup135()
 # Note 45, A2. Read just after synthesis and before shared processing.
 acc=[]
 def tap(s,ins):
  if s.pc==0xbe12bf:acc.append(floats(x,s.mem.r(C['buf'])).copy())
 x.s.on_insn=tap;x.s.on_insn_pcs={0xbe12bf}
 for j in range(length):
  w=np.clip((j/length-.12)/.76,0,1)
  m=0.5-0.5*np.cos(w*2*np.pi)
  b=min(j,63)
  f=e.frame(b,n=1,note=45,trig=False);f.header(FR.MACHINE,0,t)
  if t==18:
   slots=ly.slots;v=ly.initial.copy()
   v[1]=0;v[8]=67+22*m;v[9]=100;v[11]=127;v[18]=127*mode
  if t==17:
   slots=dr.slots+[25,64]
   v=[64,51,72,0,64,64,0,106]+[106,62,105,37,41,88,25,18]+[64 if mode!=1 else 64+63*np.sin(w*2*np.pi),127 if mode==2 else 0]
  for lane,k in zip(slots,v):f.param(0,lane,int(256*k))
  if j==1:f.trigger(0,masks=(34,38))
  x.go(setup(f,b).to_bytes())
  assert not x.r(G.SKIPMASK) and not x.r(G.BLOWN_COUNT)
  if j==32:print('hits',len(acc),flush=True);assert len(acc)>=31
 a=np.concatenate(acc).astype(float)
 assert len(a)>=(length-2)*32
 assert np.isfinite(a).all() and np.max(abs(a))>0 and (np.std(a[-3200:])>1e-4)
 d=1440;env=np.sin(np.linspace(0,np.pi*.5,d))**2;a[:d]*=env;a[-d:]*=env[::-1]
 print('dry',t,mode,'samples',len(a),'peak',abs(a).max(),'rms',np.std(a),flush=True)
 return a
def save(name,arr):
 for i in range(len(arr)-1):assert np.max(abs(arr[i]-arr[i+1]))>1e-3
 v=np.concatenate([np.r_[a,np.zeros(7000)] for a in arr])
 path=local127.p/(name+'.wav')
 with wave.open(str(path),'wb') as w:
  w.setparams((1,2,48000,0,'NONE','not compressed'))
  w.writeframes(np.rint(22500*v/np.max(abs(v))).astype('<i2').tobytes())
 print('PASS',name,round(len(v)/48000,2),sha256(path.read_bytes()).hexdigest())
save('CYCLE-SYNC',[segment(18,i) for i in range(2)])
save('SPECTRAL-SHFT-COMB',[segment(17,i) for i in range(3)])
