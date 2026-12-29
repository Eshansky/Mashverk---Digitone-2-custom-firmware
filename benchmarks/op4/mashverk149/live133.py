"""Check the OS pattern getter and sampler queue in the actual boot snapshot, in emulator RAM only."""
from emu import snapshot
import json,struct,hashlib
from pathlib import Path
import unicorn.m68k_const as K
p=Path(__file__).parent
sy=json.loads((p/'symbols.json').read_text())
print((p/'stage/SHA256SUMS').read_text().strip())
f=p/'after-resume.snap'
m,_,_=snapshot.restore(str(f))
u=m.uc
m.install_isa_patches_scoped((p/'cf.bin').read_bytes(),0x40000400)
def read(a,n=4):return int.from_bytes(u.mem_read(a,n),'big')
def call(addr,*args):
 sp=0x405c5400
 u.reg_write(K.UC_M68K_REG_SR,0x2000)
 u.mem_write(sp,struct.pack('>'+'I'*(1+len(args)),0x40000410,*args))
 u.reg_write(K.UC_M68K_REG_A7,sp)
 u.emu_start(addr,0x40000410,count=500000)
 assert u.reg_read(K.UC_M68K_REG_PC)==0x40000410
 return u.reg_read(K.UC_M68K_REG_D0)
kit=read(0x800052a0)
seq=read(0x42c5a9a0)
app=call(0x4018a97a)
ctx=call(0x4003efde,app)
model=read(ctx+44)
pool=call(read(read(model)+40),model)
print('kit',hex(kit),'pattern',hex(seq),'native OS table getter',hex(pool),'offset',pool-seq)
assert pool==seq+97872 and 0x40000400<=kit<0x46800000-52-16*1163
mask=0x405c5600
def masks():
 call(sy['selection133'],mask,mask+24)
 def bits(b):
  return {i for i in range(192) if read(b+4*(i>>5))&(1<<(i&31))}
 return bits(mask),bits(mask+24)
print('original boot masks',masks())
for t in range(16):u.mem_write(kit+52+1163*t+222,bytes([0]))
assert masks()==(set(),set())
u.mem_write(seq+122196,b'\x00\x80')
u.mem_write(seq+122201,b'\0')
for track,kind,at,v in [(2,15,41,0),(3,18,52,127)]:
 s=kit+52+1163*track
 u.mem_write(s+222,bytes([kind]))
 for i in (35,at):u.mem_write(s+20+i*2,bytes([64,0]))
 u.mem_write(seq+1701*track+254,b'\x78\x01')
 assert call(0x4003ceee,model,track,127,at,v<<8)&255
 assert call(0x4003cdba,model,track,127,at)&65535==v<<8
print('edited in emulator RAM',masks())
assert masks()==({0,128},{0,63,128,191})
print('PASS native OS table getter and active model p-locks from cold start snapshot')
