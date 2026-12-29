from pathlib import Path
exec(Path('scripts/amt58_cf.py').read_text().split('for wave in range')[0])
r=0x468fffcc+259*60
for t in [9,0,9,7,9,6,9,1,9]:
 select(t)
 assert rd(r+12)==(0x7f00 if t==9 else 0x200),(t,rd(r+12))
print('CZ limit and stock restore PASS')
for j in (5,7):
 for n in range(cz.top[j]+1):
  raw=cz.raw(j,n)
  call(0x40037b74,ps,oid[j],raw,0,0,1,1)
  assert call(0x4003713c,ps,oid[j])==raw,(j,n)
  call(rd(0x468fffcc+60*oid[j]+52),raw,0x80060000)
  text=bytes(u.mem_read(0x80060000,12)).split(b'\0')[0].decode()
  assert text==(str(n) if j==7 else '0' if n==36 else f'{n-36:+d}'),(j,n,text)
  pos=(slots[j]-25)*2
  assert frame()[pos:pos+2]==struct.pack('>H',raw),(j,n)
 print(j,'range PASS')
for k in range(3):
 u.mem_write(0x4463ed18,bytes(0x1800))
 u.mem_write(snd+20,bytes(202))
 u.mem_write(snd+20+2*46,bytes([64,0]))
 u.mem_write(snd+22+16*k,struct.pack('>8H',0x7000,0x100,0x4000,46<<8,0x100,0,0,0x5000))
 y=set()
 for depth in range(0x4101,0x5101,0x137):
  u.mem_write(snd+36+16*k,struct.pack(">H",depth))
  y.add(frame()[42])
 print('LFO',k+1,sorted(y))
 assert len(y)>1 and max(y)>2
# Keep CZ running on track 1 while the panel displays another machine.
u.mem_write(0x42431a6c,b'\x01')
u.mem_write(snd+1163+222,bytes([1]));call(sy['wr_names'])
assert rd(r+12)==0x200
u.mem_write(snd+20,bytes(202))
u.mem_write(snd+20+2*46,bytes([110,0]))
print('Background XMOD',frame()[42])
assert frame()[42]==110
u.mem_write(snd+22,struct.pack('>8H',0x7000,0x100,0x4000,46<<8,0x100,0,0,0x5000))
y=set()
for depth in range(0x4101,0x5101,0x137):
 u.mem_write(snd+36,struct.pack('>H',depth))
 y.add(frame()[42])
print('Background LFO',sorted(y))
assert len(y)>1 and min(y)>2
