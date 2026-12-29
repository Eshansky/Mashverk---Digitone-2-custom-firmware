"""Loop actual 128x54 SYN framebuffer output at integer scale, alternating active controls."""
from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import drum_layout as dr
from struct import pack
def le(n):return pack('<H',n)
scale=4
size=le(128*scale)+le(54*scale)
dst=Path('../builds/HW40/Drums.gif')
file=bytearray(b'GIF89a'+size+b'\xf0\0\0\x0a\x0d\x0e\xf8\xf8\xf8!\xff\x0bNETSCAPE2.0\x03\x01\0\0\0')
def frame(delay):
 pix=render()
 raw=b''.join(bytes([int((x,y) in pix) for x in range(128) for _ in range(scale)])*scale for y in range(53,-1,-1))
 # GIF LZW with a bounded 9-bit dictionary.
 codes=[256];tab={};entry=raw[0]
 for x in raw[1:]:
  pair=(entry,x)
  if pair in tab:entry=tab[pair];continue
  codes.append(entry);tab[pair]=len(tab)+258;entry=x
  if len(tab)>=248:codes.append(256);tab.clear()
 codes.extend((entry,257))
 data=bytearray();bits=n=0
 for a in codes:
  bits|=a<<n;n+=9
  while n>=8:data.append(bits&255);n-=8;bits>>=8
 if n:data.append(bits)
 file.extend(b'!\xf9\x04\x04'+le(delay)+b'\0\0,\0\0\0\0'+size+b'\0\x08')
 for i in range(0,len(data),255):
  b=data[i:i+255];file.append(len(b));file.extend(b)
 file.append(0)
for t,page,i in [(5,0,0),(5,0,2),(11,1,0),(12,1,6),(12,1,7)]:
 init(t);j=8*page+i
 put(sy['smp_knob_code'],0);frame(60)
 put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
 for v in (range(52,77) if j==0 else [*range(0,127,5),127]):
  words[oid[j]]=dr.raw(j,v);frame(34 if j==1 else 6)
 put(sy['smp_knob_code'],0);frame(52)
 if j==2:
  locked=[oid[j]];frame(68);locked=[]
file.append(59);dst.write_bytes(file)
print(dst,len(file))
