"""Compare the packed SHARC program against a double-precision reference."""
from pathlib import Path
exec(Path('scripts/live81_check.py').read_text().split('for ping in [0,256]:')[0])
import dj79
m=0x284000
put(z.P.BUFFERS,m)
for i in range(1,16):put(z.P.BUFFERS+4*i,m+128*i)
for ch in range(32):fput(m+128+ch*4,-.675+.01*ch)
other=[get(m+128+j*4) for j in range(32)]
put(z.ACTIVE,1)
prev=0
u=v=blend=err=peak=0.
indices=set()
for b,desired in enumerate([1]*12+[127]*148+[1]*138+[0,0,100,0,10,110,110,0]):
 put(z.COLOUR,desired)
 if prev and desired:
  now=prev+max(-1,min(1,desired-prev))
 else:now=desired
 indices.add(now)
 p=now or prev or 64
 g=math.tan(math.pi*dj79.cutoff(p)/48000)
 target=min(1.,abs(now-64)/6) if now else 0
 ramp=(target-blend)/32
 out=[]
 for j in range(32):
  t=32*b+j
  x=.16*math.cos(.013*t)+.18*math.sin(1.47*t)+.17*math.sin(.102*t)
  fput(m+4*j,x)
  hi=(x-v-u*(g+1/dj79.Q))/(1+g*(g+1/dj79.Q))
  band=u+g*hi;low=v+g*band
  u=band+g*hi;v=low+g*band
  blend+=ramp
  out.append(x+blend*((hi if p>64 else low)-x))
 if now in (0,64):u=v=0
 prev=now
 run(z.FILTER,z.D.SMP_SW)
 assert get(z.MEM+8)==now,(b,desired,get(z.MEM+8),now)
 for i,y in enumerate(out):
  x=fget(m+4*i)
  assert math.isfinite(x) and abs(x-y)<0.00015,(b,desired,i,x,y)
  err=max(err,abs(x-y));peak=max(peak,abs(x))
 assert other==[get(m+128+j*4) for j in range(32)]
assert len(indices)==128
print('Full sweeps both ways, crossover, bypass, unselected neighbour PASS',b+1,'blocks',err,peak)
for k in (1,32,58,63,64,65,70,96,127):
 vals=[abs(dj79.response(k,20*1000**(i/2048))) for i in range(2049)]
 print(k-64, 'Hz',round(dj79.cutoff(k)) if k!=64 else 'bypass','peak dB',round(20*math.log10(max(vals)),2))
 assert max(vals)<1.55
for k in range(1,128):
 assert max(abs(dj79.response(k,20*1000**(i/1024))) for i in range(1025))<1.55
print('127 responses PASS')
