"""Held notes with continuous controller changes and long muted components."""
from compare116 import *
import candidate116 as fw
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest(),flush=True)
a,b=new(),chosen();x,y=capture(a),capture(b)
summary=[];h=hashlib.sha256()
for j in range(9000):
 f=e.frame(j,n=8,note=52)
 for t in range(8):
  k=t%2
  f.header(FR.MACHINE,t,16+k)
  f.header(FR.NOTE,t,(40+6*t)<<8)
  vals=init[k][:]
  vals[1]=round(63.5+63.5*math.sin(j*.003+t))
  vals[2]=round(63.5+63.5*math.cos(j*.005+t))
  if k:
   vals[3]=96
   vals[6]=j//24%128
   if 2200<=j<6500:vals[9:15]=[0]*6
  else:
   vals[5]=j//7%128
   if 2200<=j<6500:vals[13:15]=[0]*2
  for s,v in zip(e.dr.slots,vals):f.param(t,s,v<<8)
  for s,v in [(81,0),(82,127),(83,32),(84,110),(85,80),(91,1),(92,1)]:f.param(t,s,v<<8)
  controls=[(j//48+t*7)%128,0,127,127,((j//16)+t*11)%128,4,127,127]
  f.put(298+146*t,0x5000|(j%8<<9)|controls[(j+7)%8])
 frame=setup(f,j).to_bytes()
 l=meter(a,frame);r=meter(b,frame)
 main,tr=verify(a,b,x,y)
 h.update(main.tobytes());h.update(tr.tobytes())
 summary.append((cycles(l)*.00015,cycles(r)*.00015,float(np.max(abs(main)))))
 if j%1500==1499:
  window=np.array(summary[-1500:])
  assert window[-50:,2].max()>1e-6
  print(j+1,'paired blocks, avg',window.mean(axis=0)[:2].round(3),'peak',window.max(axis=0).round(5),flush=True)
print('6 seconds, 8 held notes, 8 Dispersers, 9000 paired blocks, 4300 blocks of muted partials, all outputs bit-exact, 0 skips PASS',h.hexdigest())
