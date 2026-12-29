"""Sparse copy on one page and all 128 steps with native locks present."""
from lanes146 import *
clip=0x41430000
for start,length,dt,ct in [(48,16,12,5),(0,128,6,12)]:
 clear(tab);use(tab)
 for j in range(128):
  if j%5==0:continue
  for k in range(8):
   assert setlane(ct,j,k+2,0x600|(j+k)%128)
  assert write(ct,j,67,0x3800)
 u.mem_write(clip,dump(tab,sz))
 for i in range(8):
  rec=clip+i*258
  assert get16(rec)==((83+i)<<8|0x20|ct)
  call(sym['sl_paste'],rec,rec,tab,start,length,dt,ct,clip)
 save()
 for j in range(128):
  assert read(ct,j,67)==(65535 if j%5==0 else 0x3800)
  assert read(dt,j,67)==65535
  for k in range(8):
   expected=0x600|((j-start+k)%128) if start<=j<start+length and (j-start)%5 else 65535
   assert getlane(dt,j,2+k)==expected,(dt,j,k,hex(expected),hex(getlane(dt,j,2+k)),[hex(get16(back+258*i)) for i in range(20)])
 print('PASS',length,'sparse FX paste and source identity')
clear(tab);use(tab)
for k in range(79):assert write(0,3,k,0x1500)
raw=dump(tab,sz);clear(clip)
u.mem_write(clip,bytes([83,0x21,0x06,0x01]));u.mem_write(clip+258,bytes([67,1,20,0]))
call(sym['sl_paste'],clip,clip,tab,16,1,1,1,clip)
assert raw==dump(tab,sz)
assert write(1,16,67,20<<8)
print('PASS clip near capacity leaves final row available for regular p-lock')
