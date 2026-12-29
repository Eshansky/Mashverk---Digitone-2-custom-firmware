"""Lossless two-colour framebuffer recording. Use short 9-bit GIF code blocks."""
from pathlib import Path
import struct
root=Path(__file__).parent
data=(root/'cycle134.raw').read_bytes()
assert len(data)==50*2*128*54 and set(data)=={0,1}
scale=4;W=scale*128;H=scale*112
le=lambda *a:struct.pack('<'+'H'*len(a),*a)
def lzw(raw):
 d={};code=256;k=0;buf=0;out=bytearray()
 def emit(v):
  nonlocal buf,k
  buf|=v<<k;k+=9
  while k>=8:out.append(buf&255);k-=8;buf>>=8
 emit(256);prev=raw[0]
 for v in raw[1:]:
  key=prev*2+v
  if key in d:prev=d[key];continue
  emit(prev);d[key]=258+len(d);prev=v
  if len(d)>=250:
   emit(256);d.clear()
 emit(prev);emit(257)
 if k:out.append(buf)
 return b'\x08'+b''.join(bytes([len(out[i:i+255])])+out[i:i+255] for i in range(0,len(out),255))+b'\0'
def image(raw):
 s=bytearray()
 for j in range(108):
  if j==54:s+=bytes(W*4*scale)
  s+=b''.join(bytes([n])*scale for n in raw[j*128:j*128+128])*scale
 assert len(s)==W*H
 return b'!\xf9\x04\x04'+le(4)+b'\0\0,'+le(0,0,W,H)+b'\0'+lzw(s)
out=b'GIF89a'+le(W,H)+b'\xf0\0\0\x0a\x0a\x0a\xff\xff\xff!\xff\x0bNETSCAPE2.0\x03\x01\0\0\0'
out+=b''.join(image(data[j:j+108*128]) for j in range(0,len(data),108*128))+b';'
(root/'CYCLE-HW143.gif').write_bytes(out)
print('50 frames',W,H,len(out))
