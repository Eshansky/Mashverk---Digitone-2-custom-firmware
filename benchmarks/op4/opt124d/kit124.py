from headroom import *
import candidate124 as checked
print(hashlib.sha256(checked.syx.read_bytes()).hexdigest())
def checkmix(n,count):
 x,y=Run(new),Run(checked)
 a,b=capture(x.x),capture(y.x)
 rows=[];seen=set();peak=0.
 for j in range(count):
  types=[6,16,6,17,12,13,14,11,6,9,7,8,5,6,10,6][:n]
  roll=(j//96)%n
  types=types[roll:]+types[:roll]
  f=e.make(2,[min(14,t)for t in types])
  for t,k in enumerate(types):
   f.header(FR.MACHINE,t,k);f.header(FR.NOTE,t,(39+t*2)<<8);f.header(FR.LEVEL,t,91<<8)
   if k==6:
    for adr,val in compare.series('all',j,t).items():f.param(t,adr,val)
   if k in (16,17):
    for adr,val in zip(e.dr.slots[:16],init[k-16]):f.param(t,adr,int(val*256))
   f.header(FR.FILTER,t,(8,9,10,0)[(t+j//96)%4])
   f.sound(t,{66+i:v<<8 for i,v in enumerate([65,75,81,82,0,0,15,98,24,1])})
   if j%96==1 or j%64==1+t:f.trigger(t,masks=(34,38,40))
   m=(t+j//48)%4
   if m==0:word=0x6000|((j%8)<<9)|[70,61,79,99,45,77,52,103][(j+7)%8]
   elif m==1:word=0x6080|((j%8)<<9)|[12+(j//8)%37,112,32,101,0,40,80,120][(j+7)%8]
   elif m==2:word=0x5000|((j%8)<<9)|default[(j+7)%8]
   else:word=0
   f.put(298+t*146,word)
  packet=setup(f,j).to_bytes()
  c=x.go(packet);d=y.go(packet)
  s,v=verify(x.x,y.x,a,b);peak=max(peak,abs(s).max());seen.update(np.nonzero(np.any(v,axis=1))[0].tolist())
  rows.append([c,d])
  assert not y.r(G.BLOWN_COUNT) and not y.r(G.SKIPS)
  if j%192==191:print(j+1, 'frames', (np.array(rows).max(axis=0)*100/P).round(2))
 print('mixed kit',n,count,'seen',sorted(seen),'audio peak',peak,'mean',(np.mean(rows,axis=0)*100/P).round(2),'max',(np.max(rows,axis=0)*100/P).round(2),'identical')
 assert len(seen)==n and not y.r(G.BLOWN_COUNT) and y.r(G.SKIPS)==0
checkmix(16,768)
print('PASS')
