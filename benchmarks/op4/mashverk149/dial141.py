from pathlib import Path
exec(Path(__file__).with_name('snap140.py').read_text().split('for t,j in [(16,0)')[0])
for t,idx in [(18,18),(17,16),(17,17)]:
 rows=settype(t);oid=sum(rows,[]);slots=[rd(0x468fffcc+60*i+4) if i else 0 for i in oid]
 print(t,rows[2],'new',idx,oid[idx],slots[idx],rd(0x468fffcc+60*oid[idx]+12))
 for dr in (1,-1):
  writeval(idx,(0 if dr==1 else 127)<<8)
  for _ in range(18):
   old=readval(idx)
   dx=delta(2,idx%8,dr*12)
   if dx:call(0x40037b74,ps,oid[idx],max(0,min(32512,old+dx)),0,0,1,1)
   v=readval(idx)
   assert ((v-old)*dr>=0 and v<=32512),(idx,old,v)
  print('end',v)
  assert v==(32512 if dr>0 else 0)
 if t==17:
  snap(t,idx,23<<8,1,(64 if idx==16 else 32)<<8)
  snap(t,idx,88<<8,-1,64<<8)
print('PASS physical getters, bounds and snap')
