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
for t,j in [(16,0),(17,0),(18,0),(18,8),(18,16)]:
 snap(t,j,67<<8,-1,64<<8);snap(t,j,67<<8,1,19408 if (t,j)==(18,16) else 76<<8)
for j in [1,9,17]:
 for d in [-1,1]:snap(18,j,32<<8,d,25600 if d==1 else 0)
for j in [5,6,13,14,20,22]:
 snap(18,j,20<<8,1,64<<8);snap(18,j,64<<8,-1,1<<8)
for j in range(4,8):snap(16,j,43<<8,1,84<<8)
for j in range(8,12):snap(16,j,45<<8,1,64<<8)
for j in (4,5):snap(17,j,58<<8,1,64<<8)
for j in range(7,16):snap(17,j,22<<8,1,100<<8)
snap(19,0,60<<8,1,64<<8)
print('PASS FUNC snap TUNE, levels, centre, interval and waveform')
