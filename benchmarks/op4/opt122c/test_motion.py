from compare import *
import json
from pathlib import Path
from itertools import product
import struct
# Real T9 bass and extreme movement of every operator FLT across bypass.
real=json.loads(Path('../music/H01-Session/kit.json').read_text())['9']
assert real['ty']==6
def motion(x,y,c1,c2,case,blocks):
 n=4
 samples=[];a=b=None
 pcm=hashlib.sha256()
 seen=set()
 for j in range(blocks):
  f=e.make(2,[6]*n)
  for i in range(n):
   f.header(FR.MACHINE,i,6);f.header(FR.LEVEL,i,88<<8)
   note=36 if case=='bass' else [0,36,79,127][i]
   f.header(FR.NOTE,i,note<<8);f.header(FR.FILTER,i,0)
   if case=='bass':
    f.sound(i,{k:real['v'][k] for k in range(25,100) if k not in (93,94)})
   else:
    v=base[:]
    if type(case)==int:
     v[0]=[0,2,7,11][i];v[40:44]=[case]*4
     if j>=64:v[44:]=[12,52,96,127]
    else:
     v[0]=(j//7+3*i)%12
     v[1]=127;v[2]=(j//3+i)%4;v[3]=(j//5+i)%5
     v[7]=(j//9+i)%3
     v[40:44]=[(j//3+i+l)%10 for l in range(4)]
     # A hold at zero, then a continuous ramp through 64 and changes faster than the slew.
     v[44:]=[0]*4 if j<36 else [min(127,j-36)]*4 if j<165 else [[0,64,127,62,67][(l+i+j//7)%5] for l in range(4)]
     for l in range(4):
      v[8+l*8:16+l*8]=[i%2,(j*7+3*l)%128,j%128,(i+j*3)%128,0 if i==0 else i*2,3,41,78]
    for a,b in packed(v).items():f.param(i,a,b)
   if j in (1,167,201) or (j in (69,71,145) and case!='movement'):f.trigger(i,masks=(34,38,40))
   if j==195 or (j in (53,70) and case!='movement'):f.trigger(i,masks=(36,))
  frame=setup(f,j).to_bytes()
  x.go(frame);c=measure(x)
  y.go(frame);d=measure(y)
  m,voices=verify(x.x,y.x,c1,c2)
  pcm.update(m.tobytes())
  samples.append([np.mean(c),np.mean(d)])
  start=D.MNM_RENDER_DM+512
  for k in range(n):
   for w0 in range(56):
    aa=start+224*k+4*w0
    assert x.r(aa)==y.r(aa),(case,j,k,w0,x.r(aa),y.r(aa))
    if w0>=52:seen.add(x.r(aa))
 if case=='movement':assert set(range(128))<=seen,seen
 def gain(z):
  t=np.mean(z,axis=0);return round(100*(1-t[1]/t[0]),3)
 print('exact',case,blocks,'savings',gain(samples[9:62]),gain(samples[82:]),'FLTs',len(seen),pcm.hexdigest()[:12],flush=True)
for case in ['movement','bass',*range(10)]:
 x=Run(old);y=Run(cand)
 motion(x,y,capture(x.x),capture(y.x),case,288 if type(case)==str else 128)
