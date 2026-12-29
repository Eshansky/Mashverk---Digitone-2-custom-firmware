from pathlib import Path
exec(Path(__file__).with_name('enc127.py').read_text().split('def accepted')[0])
oid=[321,322,323,325,327,328,324,329]
rows=[oid]
u.mem_write(snd+222,bytes([19]));call(sy['wr_names'])
for typ in (0,7,18,19):
 u.mem_write(snd+222,bytes([typ]));call(sy['wr_names'])
 for d in [1,-1,2,-2,5,-5,30,-30]:
  call(0x40037b74,ps,328,(0 if d>0 else 16)<<8,0,0,1,1)
  for j in range(1,23):
   pos=turn111(0,5,d)
   assert pos==(min(16,j) if d>0 else max(0,16-j))<<8,(typ,d,j,pos)
print('PASS ENV..T16 in both directions, no acceleration or wrap on four machines')
