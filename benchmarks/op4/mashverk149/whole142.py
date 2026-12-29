from pathlib import Path
exec(Path(__file__).with_name('enc127.py').read_text().split('def accepted')[0])
from collections import Counter
def names(rid):
 r=0x468fffcc+60*rid
 return bytes(u.mem_read(rd(r+40),26)).split(b'\0')[0].decode('ascii','replace')
def slot(rid):return rd(0x468fffcc+60*rid+4)
def stock():return [bytes(u.mem_read(0x468fffcc+60*i,60)) for i in range(200,321)]
u.mem_write(snd+222,b'\x01');call(sy['wr_names']);ref=stock()
for t in [0,1,2,3,5,6,*range(8,22),1]:
 u.mem_write(snd+222,bytes([t]));call(sy['wr_names'])
 rows=[[rd(call(0x400c24ee,t,q)+8+4*k)for k in range(8)]for q in range(call(0x400c24d2,t))]
 oid=sum(rows,[]);slots=[slot(i)if i else 0 for i in oid]
 dup=Counter(k for k in slots if k)
 assert {k:n for k,n in dup.items()if n>1}==({35:2,41:2} if t==15 else dict.fromkeys([30,31,36,38,40,41,42,43],2) if t==6 else {}),(t,dup)
 if t<5:
  assert ref==stock(),t
  print('stock',t,len(dup),'slots');continue
 assert all(25<=k<=64 for k in dup),(t,dup)
 for j,id in enumerate(oid):
  if not id:continue
  writeval(j,64<<8)
  other=bytes(u.mem_read(snd+20,202))
  for d in [+12,-12]:
   for _ in range(2):
    old=readval(j)&65535
    dx=delta(j//8,j%8,d)
    if dx:call(0x40037b74,ps,id,max(0,min(32512,old+dx)),0,0,1,1)
    val=readval(j)&65535
    assert val<=32767,(t,j,id,val)
  now=bytes(u.mem_read(snd+20,202));offs=set(i//2 for i in range(202)if other[i]!=now[i])
  assert not offs-{slots[j]},(t,j,slots[j],offs)
  if rd(0x468fffcc+60*id+12)<32512:
   print('short',t,j,names(id),id,rd(0x468fffcc+60*id+12)>>8,old>>8,val>>8)
 print('scan',t,len(dup))
print('PASS native pages and restored original records')
