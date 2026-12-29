from pathlib import Path
src=Path(__file__).with_name('native111.py').read_text()
exec(src[:src.index('for k in (1,5):')])
import layout131 as ly
oid=ly.ids;slots=ly.slots
t=18
u.mem_write(snd+222,bytes([t]));call(sy['wr_names'])
rows=[[rd(call(0x400c24ee,t,pg)+8+4*k) for k in range(8)] for pg in range(3)]
assert sum(rows,[])==ly.screen
def accepted(j,k,d):
 writeval(j,k<<8)
 for tick in range(32):
  q=delta(j//8,j%8,d)
  if not q: continue
  assert q*d*(-1 if j in (4,12) else 1)>0,(j,k,d,q)
  call(0x40037b74,ps,oid[j],max(0,min(32512,(k<<8)+q)),0,0,1,1)
  return readval(j)
 raise AssertionError((j,k,d,"unresponsive"))
for j in range(24):
 if j==18:continue
 for d in [4,-4,20,-20]:
  k=4 if j in (7,15) else 64 if j!=18 else 45 if d>0 else 85
  x=accepted(j,k,d)
  assert (x-(k<<8))*d*(-1 if j in (4,12) else 1)>0 and x<=32512,(t,j,d,x)
 event(17,1)
 if j in (0,1,8,9,16,17):
  for d in [-1,1]:
   v=accepted(j,67,d)
   assert v==(19408 if j==16 and d>0 else ((64 if d<0 else 76) if j%8==0 else (0 if d<0 else 100))<<8),(j,d,v)
 event(17,0)
for func in (0,1):
 event(17,func)
 for j in (3,11):
  for k in range(128):
   for d in (-33,-1,1,37):
    got=accepted(j,k,d)
    nextpos=(((k//16+1)*16 if d>0 else (k-1)//16*16) if func else k+(1 if d>0 else -1))
    assert got==max(0,min(nextpos,127))<<8,(func,k,d,got,nextpos)
print('CYCLE 23 controls, TUN/LEV + FUNC, SLOT bounds and normal/fast sweeps and FUNC x16 PASS')
