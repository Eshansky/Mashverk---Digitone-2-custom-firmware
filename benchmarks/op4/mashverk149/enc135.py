from pathlib import Path
exec(Path(__file__).with_name('enc127.py').read_text().split('def accepted')[0])
for pg in [0,1]:
 for direction in [-1,1]:
  writeval(8*pg+7,(0 if direction==1 else 11)<<8)
  for k in range(1,15):
   got=turn111(pg,7,direction*8)>>8
   assert got==(min(k,11) if direction==1 else max(11-k,0)),(got,k,direction)
 for an in range(12):
  writeval(8*pg+7,an<<8)
  for d in [1,-1]:
   s=127 if d==1 else 0
   writeval(8*pg+4,s<<8)
   out=[]
   for k in range(512):
    val=turn111(pg,4,d)>>8
    assert (val-s)*d<=0,(s,val,pg,d)
    if val!=s:out.append(val)
    s=val
    if s==(0 if d==1 else 127):break
   assert s==(0 if d==1 else 127),(s,d,an,pg,k)
   if an>=5:assert len(out)==15
print('PASS A/B 12 ANIM and SPD both directions, stops and 16 synced divisions')
u.mem_write(snd+222,bytes([19]));call(sy['wr_names'])
oid=ly.ids[:2];slots=ly.slots[:2]
rows=[[rd(call(0x400c24ee,19,0)+8+4*k) for k in range(8)]]
for d in [-1,1]:
 writeval(0,(0 if d==1 else 127)<<8)
 for k in range(1,19):
  got=turn111(0,0,31*d)>>11
  assert got==(min(k,15) if d==1 else max(15-k,0)),(got,d,k)
 writeval(1,64<<8)
 assert (turn111(0,1,d*6)-16384)*d>0
print('PASS BUS SRC sweeps 1..16, no wraparound, WID both directions')
