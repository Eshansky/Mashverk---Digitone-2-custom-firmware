from pathlib import Path
exec(Path(__file__).with_name('enc127.py').read_text().split('def accepted')[0])
def settype(t):
 u.mem_write(snd+222,bytes([t]));call(sy['wr_names'])
 return [[rd(call(0x400c24ee,t,q)+8+4*k) for k in range(8)]for q in range(call(0x400c24d2,t))]
def snap(t,j,raw,dr,expect):
 global rows,oid,slots
 rows=settype(t);oid=sum(rows,[]);slots=[rd(0x468fffcc+60*i+4) if i else 0 for i in oid]
 writeval(j,raw);event(17,1)
 old=readval(j)
 for tick in range(24):
  dx=delta(j//8,j%8,dr)
  if dx:break
 if dx:call(0x40037b74,ps,oid[j],max(0,min(32512,old+dx)),0,0,1,1)
 actual=readval(j)
 event(17,0)
 assert actual==expect,(t,j,old,dx,actual,expect)

for t in [20,21]:
 snap(t,0,67<<8,-1,64<<8);snap(t,0,67<<8,1,76<<8)
 for d in (1,-1):
  for j in ([1,2,3,7] if t==20 else [7]):snap(t,j,50<<8,d,(100 if d>0 else 0)<<8)
for j in [4,5,6]:
 snap(20,j,17<<8,1,32<<8)
for j in [1,2,3,4,5,6]:
 unit=16 if j in [1,2,6] else 32
 for d in [1,-1]:
  for a in range(0,128,unit):snap(21,j,a<<8,d,min(128-unit,max(0,a+unit*d))<<8)
print('PASS octave snaps, levels, dial stops and all discrete choices')
