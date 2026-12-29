from op4_coldfire import *
from dnfw import slides
pat=0x80030000;stored=0x80060000;back=0x80080000
u.mem_write(pat+27216,b"\xff"*70656)
u.mem_write(pat+122196,b'\x00\x80')
u.mem_write(pat+97872,b'\xff'*(80*258))
for step in (0,15,63,127):
 u.mem_write(pat+2*step,b'\x03\x81')
 u.mem_write(pat+256+step,b'\x3c')
for i,(slot,tid) in enumerate([(66,0),(slides.RAM_SLD,slides.RAM_TAG),(slides.RAM_SLEN,slides.RAM_TAG)]):
 row=pat+97872+258*i
 u.mem_write(row,bytes([slot,tid]))
 for j,step in enumerate((0,15,63,127)):
  x=[(0,32,64,127)[j]<<8,1,j+1][i]
  u.mem_write(row+2+step*2,struct.pack('>H',x))
call(0x400de7a8,stored,pat,0)
assert call(0x400de616,back,stored,0)&255
for i in range(3):
 off=97872+258*i
 a=bytes(u.mem_read(pat+off,258));b=bytes(u.mem_read(back+off,258))
 assert a==b,(a[:9],b[:9])
print('DAMP SLD SLEN lock roundtrip OK')
