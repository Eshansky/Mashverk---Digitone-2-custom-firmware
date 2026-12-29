from pathlib import Path
import struct, hashlib, json
from dnfw.mods import platform
from dnfw.firmware.load import load
p=Path(__file__).resolve().parent
def read(d,v):
 fw=(d/f'stage/DN2-HW{v}-OS1.11.syx').read_bytes()
 print('HW'+str(v),hashlib.sha256(fw).hexdigest())
 assert hashlib.sha256(fw).hexdigest()==(d/'stage/SHA256SUMS').read_text().split()[0]
 body,ch=platform.split(load(fw).container.find(3).unpack())
 syms={}
 for f in ['env','symbols']:
  syms.update(json.loads((d/f'cf/hw41/{f}.json').read_text()))
 chunks={c.load:c.image for t,b in ch if t==platform.area.CODE for c in [platform.area.CodeChunk.unpack(b)]}
 return body,syms,chunks
m,old,src=read(p.parent/'icons113',113)
n,new,dst=read(p,'113a')
def be(x):return struct.pack('>I',x)
def rd(buf,i):return int.from_bytes(buf[i:i+4],'big')
def audit(a,b,addr):
 expected=bytearray(a)
 hits=0
 for k in sorted(old.keys()&new.keys()):
  if old[k]==new[k]:continue
  fp=be(old[k]);tp=be(new[k]);i=0
  while True:
   i=a.find(fp,i)
   if i<0:break
   if b[i:i+4]==tp:
    expected[i:i+4]=tp; hits+=1
   i+=4
 print(hex(addr),'matched updated symbol references',hits)
 if expected!=b:
  print('unexplained diffs',[(hex(i+addr),a[i-3:i+3].hex(),b[i-3:i+3].hex()) for i in range(len(a))if expected[i]!=b[i]][:32])
 return expected==b
idx=0x400275ca-platform.BASE
assert n[idx:idx+2]==bytes.fromhex('4ef9')
addr=rd(n,idx+2)-0x4670f000
fx=dst[0x4670f000]
assert fx[addr:addr+12]==bytes.fromhex('4e714feffff048d703034eb9')
assert rd(fx,addr+12)==new['transport77']
print('PERFORM startup frame relay',hex(rd(fx,addr+12)),'matches linked transport77 PASS')
ok=audit(m,n,platform.BASE)
ok &= audit(src[0x4670f000],fx,0x4670f000)
assert ok
print('Every changed byte in the main program and FX relay accounted for by the linker PASS')
