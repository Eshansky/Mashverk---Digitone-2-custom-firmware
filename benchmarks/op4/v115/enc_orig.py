from pathlib import Path
src=Path(__file__).with_name('native111.py').read_text()
exec(src[:src.index('for k in (1,5):')])
for t in [16,17]:
 u.mem_write(snd+222,bytes([t]));call(sy['wr_names'])
 rows=[[rd(call(0x400c24ee,t,pg)+8+4*k) for k in range(8)]for pg in range(2)]
 for j in range(16):
  pg,k=divmod(j,8)
  for d in [1,-1,20,-20]:
   writeval(j,64<<8)
   x=turn111(pg,k,d)
   assert (x-(64<<8))*d>0 and x<=32512,(t,j,d,x)
  event(17,1)
  for d in (-1,1):
   writeval(j,67<<8);x=turn111(pg,k,d)
   if not j:assert x==(64 if d<0 else 76)<<8,(t,j,d,x)
   elif t==16 and j in (4,5,6,7):assert x==(42 if d<0 else 84)<<8,(t,j,d,x)
   else:assert (x-(67<<8))*d>0,(t,j,d,x)
  event(17,0)
 print(t,'16 encoders normal/fast and FUNC pass')
