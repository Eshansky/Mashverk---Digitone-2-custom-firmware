from pathlib import Path
src=Path(__file__).with_name('native111.py').read_text()
exec(src[:src.index('for k in (1,5):')])
for t in [16,17]:
 u.mem_write(snd+222,bytes([t]));call(sy['wr_names'])
 rows=[[rd(call(0x400c24ee,t,pg)+8+4*k) for k in range(8)]for pg in range(2)]
 for j in range(16):
  pg,k=divmod(j,8)
  r=[]
  for d in [1,-1,10,-10]:
   writeval(j,64<<8);q=delta(pg,k,d)
   if q:call(0x40037b74,ps,oid[j],max(0,min(32512,(64<<8)+q)),0,0,1,1)
   r.append((q,readval(j)-16384))
  event(17,1)
  r.append([turn(j,67<<8,d)>>8 for d in (-1,1)])
  event(17,0)
  if t==16 or j<2:print(t,j,r)
