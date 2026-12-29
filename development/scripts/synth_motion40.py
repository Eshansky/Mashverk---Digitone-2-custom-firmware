"""Loop actual 128x54 SYN framebuffer output at integer scale, alternating active controls."""
from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import drum_layout as dr
from struct import pack
def le(n):return pack('<H',n)
scale=4
size=le(128*scale)+le(54*scale)
dst=Path('../builds/HW40/Synths.gif')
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
for t,page,i,top in [(7,0,1,127),(7,1,4,127),(8,0,1,127),(8,1,0,7),(9,2,1,99),(9,2,5,99),(10,0,3,127),(10,1,4,127)]:
 init(t);j=8*page+i
 put(sy['smp_knob_code'],0);frame(42)
 put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
 for v in range(top+1) if top<20 else [round(top*k/18) for k in range(19)]:
  words[oid[j]]=raw(j,v);frame(13 if top<20 else 6)
 put(sy['smp_knob_code'],0);frame(38)
 if t==10 and page==0:
  locked=[oid[j]];frame(68);locked=[]
file.append(59);dst.write_bytes(file)
print(dst,len(file))
