from pathlib import Path
import struct
root=Path(__file__).parent
from ident146 import dump
def gif(frames,dest,s=5):
 size=struct.pack('<HH',128*s,64*s)
 data=bytearray(b'GIF89a'+size+bytes([240,0,0])+bytes([8]*3+[250]*3)+b'\x21\xff\x0bNETSCAPE2.0\x03\x01\x00\x00\x00')
 def comp(txt):
  out=bytearray();bit=n=0;bits=3
  def emitCode(c):
   nonlocal bit,n
   bit|=c<<n;n+=bits
   while n>=8:out.append(bit&255);bit>>=8;n-=8
  emitCode(4);idx=6;d={};key=txt[0]
  for b in txt[1:]:
   z=key*2+b
   if z in d:key=d[z];continue
   emitCode(key)
   if idx>=1<<bits:bits+=1
   d[z]=idx;idx+=1;key=b
  emitCode(key)
  if idx>=1<<bits:bits+=1
  emitCode(5)
  if n:out.append(bit&255)
  assert idx<4096
  for a in range(0,len(out),255):
   row=out[a:a+255];data.append(len(row));data.extend(row)
  data.append(0)
 for i,a in enumerate(frames):
  dt=round((i+1)*10/3)-round(i*10/3)
  data.extend(b'\x21\xf9\x04\x04'+struct.pack('<H',dt)+b'\0\0\x2c'+bytes(4)+size+bytes([0,2]))
  comp(b''.join(b''.join(bytes([(x,y) in a])*s for x in range(128))*s for y in range(64)))
 dest.write_bytes(data+b'\x3b')
from mashmark import ink, N
fr=[ink(i) for i in range(N)]
dump(root/'Mashverk.png',[fr[19]],5)
dump(root/'Ring-Frames.png',[fr[i] for i in (0,14,29,43)],3)
gif(fr,root/'Mashverk.gif')
