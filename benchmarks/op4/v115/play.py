from bridge import *
import wave
from dnfw.perc import guard as G
m=new();s=m.s;g=init()
m.block(frame(0).to_bytes())
vis,out=monitor(m)
def step(par=ini,tr=False,n=1,note=60):
 vis.clear();out.clear()
 count=m.block(frame(1,par,n,note,tr).to_bytes())
 assert s.mem.r(G.SKIPMASK)==0 and not s.pcstk and not s.loopstk
 assert len(out)==n,(len(out),vis)
 return {v[1]:o[1] for v,o in zip(vis,out)}
assert not np.any(step(ini,True)[0])
print('Empty bank silent PASS')
s.on_insn=None
a=transfer(g,s,orig(),'bass',True)
b=transfer(g,s,fixture(64+2*113),'wave')
c=transfer(g,s,fixture(66),'one')
vis,out=monitor(m)
assert not np.any(step()[0])
def render(k,par=ini,note=60):
 return np.concatenate([step(par,j==0,note=note)[0] for j in range((k+31)//32)])
def save(name,x):
 with wave.open(str(W/name),'wb') as w:
  w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000)
  w.writeframes(np.clip(np.rint(x*32768),-32768,32767).astype('<i2').tobytes())
def test():
 for x in (64,63):
  for y in (65,62):
   for lp in [0,127]:
    par=[64,x,64,127,64,y,64,lp]
    r=render(416,par)
    first=(a if x==64 else a[::-1])[:416]
    second=b if y==65 else b[::-1]
    second=np.resize(second,416) if lp else np.pad(second,(0,416-len(b)))
    expect=(first*63+second*64)/127
    assert np.max(abs(r-expect))<2e-7,(par,np.max(abs(r-expect)),r[:5],expect[:5])
 print('Both directions, both layers, balance and odd-length loop PASS')
 for size in [0,127]:
  v=render(256,[64,64,64,127,127,66,127,size],note=126)
  assert np.all(v[1:]==(c[0] if size else 0)) and v[0]==c[0]
 print('One-frame, +/- range, extreme pitch PASS')
 for code in [63,64]:
  raw=a if code==64 else a[::-1]
  for semi in [-12,0,12]:
   v=render(256,[64+semi,code,64,127,64,65,0,0])
   expect=np.interp(np.arange(256)*2**(semi/12),np.arange(len(raw)),raw)
   assert np.max(abs(v-expect))<2e-6,(semi,v[:5],expect[:5],np.max(abs(v-expect)))
 print('Linear interpolation, +/- 12 semitones both ways PASS')
 from engine import bank
 lut=np.frombuffer(bank(),dtype='<f4')
 for filt in [0,32,64,90,127]:
  for dec in [0,76,127]:
   v=render(320,[64,64,filt,dec,64,65,0,0])
   x=0.;env=1.;exp=[]
   for r in a[:320]:
    x+=(r-x)*lut[128+filt]
    exp.append((x if filt<64 else r-x if filt>64 else r)*env);env*=lut[dec]
   assert np.max(abs(v-exp))<3e-6,(filt,dec,np.max(abs(v-exp)))
 print('FLT1 LP dry HP and DEC1, 15 trials PASS')
 for n in [1,4,8,12,16]:
  params=[[64,63 if t%2 else 64,64,127,64,62 if t&2 else 65,t*8,127]for t in range(n)]
  for j in range(8):
   out=step(params,j==0,n)
   for t in range(n):
    first=(a[::-1] if t%2 else a)[32*j:32*j+32];second=np.resize(b[::-1] if t&2 else b,256)[32*j:32*j+32]
    err=abs(out[t]-(first*(127-t*8)+second*t*8)/127)
    assert max(err)<2e-7,(n,t,j,max(err))
  print(n,'voices together, 8 blocks, independent audio, guard skip=0 PASS')
test()
for code in [64,63]:
 raw=a if code==64 else a[::-1]
 par=[64,code,64,127,64,65,0,0]
 chunks=[]
 for j in range((len(a)+31)//32+1):
  v=step(par,j==0)[0]
  chunks.append(v)
  if j%1000==0:print('block',j)
 full=np.concatenate(chunks)
 bad=np.where(full[:len(a)]!=raw)[0]
 assert len(bad)==0 and not any(full[len(a):]),(len(bad),bad[:10])
 save('bass-'+('forward' if code==64 else 'reverse')+'.wav',full[:len(a)])
 print('Whole file, direction',code,len(a),'bit exact plus silent tail PASS')
print('PASS')
