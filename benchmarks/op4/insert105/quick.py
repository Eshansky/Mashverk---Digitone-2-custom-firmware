"""HW100. Execute stock LFO screen and encoder mask logic, entire destination
scan, and voice LFO operator with controlled test vectors."""
from lab97 import *
from collections import Counter
assert file.is_file()
for k in (0x42430000,0x44640000,0x44500000,0x40290000):
 u.mem_write(k,(y.parent/'insert104'/('fresh/%08x.bin'%k)).read_bytes())
u.mem_write(0x401aede8,bytes.fromhex('203c800aaaa04e75'))
call(0x400dc4d0)
sy=json.loads((y/'cf/hw41/symbols.json').read_text())
exec(Path('scripts/dest23.py').read_text().split('def run(')[1].split('for ty,layout')[0].join(['def run(','']))
def half(a,v):u.mem_write(a,struct.pack('>H',v))
def r16(a):return int.from_bytes(u.mem_read(a,2),'big')
def name(i):return bytes(u.mem_read(rd(0x468fffcc+60*i+40),40)).partition(b'\0')[0].decode('ascii','replace')
def slot(i):return call(0x400dbcc4,i)
ins=[*range(333,341),*range(350,369)]
assert [slot(i) for i in ins]==list(range(109,120))+list(range(120,128))*2
snd=kit+52
u.mem_write(0x42431a6c,b'\x00')
ps=0x80040000
put(ps,0x401db7fc);put(ps+16,ps+512);put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
vec=0x80062000
def scan(mask):
 put(vec,vec+16)
 put(vec+16,vec+64,vec+64,vec+64+4*128)
 put(sp+52,mask)
 for reg,val in [(UC_M68K_REG_A7,sp),(UC_M68K_REG_A5,ps),(UC_M68K_REG_A4,0x40193f1e),(UC_M68K_REG_A2,rd(0x40039572)),(UC_M68K_REG_A3,vec),(UC_M68K_REG_D2,0)]:
  u.reg_write(reg,val)
 u.emu_start(0x4003958a,0x400395c4,count=3000000)
 assert u.reg_read(UC_M68K_REG_PC)==0x400395c4,(ty,f,mask,hex(u.reg_read(UC_M68K_REG_PC)))
 assert u.reg_read(UC_M68K_REG_D2)==101
 return tuple(rd(i)for i in range(rd(vec+16),rd(vec+20),4))
pages=[0x1e00,0xe00,0x600,0x200]
counts=Counter()
env_ids=[321,322,323,325,329]
fx_ids=[[333,334,335,336,337,340],[350,352],list(range(353,361)),[361,362,363,364,367,368]]
def expected(m,k):return ([] if k==3 else env_ids)+fx_ids[m]
for mode in range(4):
 call(env['select97'],snd,0,mode)
 for ty in [0,1,2,3,*range(5,15)]:
  for f in range(8):
   u.mem_write(snd+222,bytes([ty,f]))
   call(sy['wr_names'])
   for r in ins:assert call(rd(0x40039572),r)==0
   for k,mask in enumerate(pages):
    dest=scan(mask)
    extra=[r for r in dest if slot(r)>100]
    assert extra==expected(mode,k),(mode,ty,f,k,extra,hex(rd(0x401db7fc+80)))
    assert len(dest)==len(set(dest)) and len(dest)<=101
    if ty==0 and f==0:
     for rid in extra:
      assert call(0x40036720,ps,slot(rid))==rid,(mode,rid,slot(rid))

    assert {301,302,304}.issubset(dest),(ty,f,k,dest)
    assert all(0<=slot(r)<=127 for r in dest)
    if not ty and not f:print('insert',mode,'source',k+1,len(dest),'entries. Added:',[name(i) for i in extra])
    counts['LFO' if k<3 else 'Mod Env']+=1
print('Destination scan PASS',dict(counts))
u.mem_write(0x80004000,bytes.fromhex('a93c000000204e75'))
call(0x80004000)
buf=0x80034000
for mode in range(4):
 call(env['select97'],snd,0,mode)
 backup=row(snd)
 for ty in [0,1,2,3,*range(5,15)]:
  u.mem_write(snd+222,bytes([ty,0]))
  call(sy['wr_names'])
  for k in range(3):
   for dst in (67,95,96,98):
    u.mem_write(buf,bytes(4096))
    u.mem_write(buf+34+2*25,b'\x40\0'*76)
    u.mem_write(buf+36+16*k,struct.pack('>8H',0x7000,0x100,0x4000,dst<<8,0x100,0,0,0x5000))
    call(0x40137726,buf,0x10000,65535,65535,0x80030000,0x80030100,0)
    changed=[x for x in range(25,101) if r16(buf+34+2*x)!=16384]
    assert changed==[dst],(ty,k,dst,changed)
    counts['isolated LFO']+=1
  assert row(snd)==backup
print('3 LFO banks x 4 destinations x 14 machines x 4 inserts',counts['isolated LFO'],'PASS')
