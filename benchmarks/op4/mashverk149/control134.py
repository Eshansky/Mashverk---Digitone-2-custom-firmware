"""Sub intervals, and independent warp/position-slew behaviour of each oscillator."""
from notes131 import *
from dnfw.perc import live
C=live.layout(sin=0).C
from candidate129 import syx,hashlib
from route129 import files,reader
print(syx.name,hashlib.sha256(syx.read_bytes()).hexdigest())
for pitch in [64,76]:
 a,h,k=note({1:0,17:104,16:pitch,18:127},count=151)
 b,g,t=note({1:0,17:104,16:pitch-12,18:0},count=151)
 assert g==h and abs(h-(55 if pitch==64 else 110))<=1 and not(k or t) and np.array_equal(a,b)
print('PASS -24 / -12 identical legacy and tuned intervals')
def voice(which,warp=64,slew=0,other=False,steps=False,source=None,total=155,lfo=False):
 x=new()
 put(x,0,np.concatenate([tone(),-tone()]) if source is None else source)
 v=ly.initial.copy()
 v[1]=0;v[9]=0;v[1+8*which]=104
 v[20+2*(which^other)]=warp;v[21+2*(which^other)]=slew
 if lfo:
  v[4+8*which]=64;v[6+8*which]=127;v[7+8*which]=7
 out=[];pos=[]
 for j in range(total):
  if j==42 and steps:v[2+8*which]=127
  a,r,skip=block(x,j,v)
  assert not skip
  out.append(a[0].copy())
  state=x.s.mem.r(C["sbase"])
  pos.append(np.uint32(x.s.mem.r(state+4*(15+6*which))).view(np.float32))
 voice.pos=np.array(pos)
 return np.stack(out).astype(float)
for osc in range(2):
 ref=voice(osc)
 for w in [0,64,127]:
  m=voice(osc,warp=w)
  if w!=64:
   assert not np.array_equal(ref,m)
   assert np.array_equal(voice(osc,warp=w,other=True),ref)
  y=m[20:].ravel();s=np.abs(np.fft.rfft(np.hanning(len(y))*y,48000))
  peak=200+np.argmax(s[200:240])
  assert abs(peak-220)<=1
  print('osc',osc+1,'WRP',w,'fundamental',peak,'2nd dBc',round(20*np.log10(s[440]/s[220]),2))
 assert np.array_equal(voice(osc,slew=127),ref)
 for n in [0,64,96,110,127]:
  m=voice(osc,slew=n,steps=True)
  assert np.array_equal(ref[:42],m[:42])
  observed=voice.pos[42:]
  assert np.max(abs(m-ref))>1e-4
  alpha=max(.003,(1-.992*n/127)**2)
  expected=1-(1-alpha)**np.arange(1,len(observed)+1)
  print('osc',osc+1,'SLW',n,'at 1,10,100',observed[[0,9,99]],'maxerr',max(abs(expected-observed)))
  assert np.max(np.abs(expected-observed))<2e-5
 assert np.array_equal(voice(osc,steps=True,slew=127,other=True),voice(osc,steps=True))
 print('PASS OSC',osc+1,'independent warp and slew')
src=np.frombuffer(reader(files[1])[64:],dtype='>i2')
print(files[1].name)
assert 'Basic Sine2Saw' in files[1].name
a=voice(0,source=src,lfo=True,total=850)
b=voice(0,source=src,lfo=True,slew=127,total=850)
assert np.max(abs(a-b))>.0001 and np.max(abs(a))>0 and np.max(abs(b))>0
print('PASS Basic Sine2Saw with APOS +63 LSQR 1/4 SLW 0 versus 127, peak audio difference',np.max(abs(a-b)))
