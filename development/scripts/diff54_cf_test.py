from op4_coldfire import *
def run(a,b):
 u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(a,b,count=100)
 assert u.reg_read(UC_M68K_REG_PC)==b
run(0x400c9dec,0x400c9e3e)
assert [rd(0x42432ef4+j*4) for j in range(9)]==[113,114,115,116,117,118,332,119,121]
assert call(0x400dbcc4,332)==70
run(0x400dc800,0x400dc806)
assert rd(0x42c64ac0)==332
blob=0x80030000
dest=0x80050000
for v in range(128):
 u.mem_write(kit+18800,struct.pack('>H',v<<8))
 for ping in (0,256):
  put(0x8000686a,ping<<16|0x2345)
  run(0x400275ca,0x400275d2)
  assert rd(0x8000686a)==((ping|(0x4400|v if v else 0))<<16|0x2345)
 call(0x400dcdd0,blob,kit+18660,0)
 assert rd(blob+156)==(0x44494600|v if v else 0),(v,hex(rd(blob+156)))
 call(0x400dcd8c,dest+18660,blob,0)
 assert rd(dest+18800)>>16==v<<8
 if v in (0,1,64,127):
  call(0x400dde44,blob,kit,0)
  call(0x400ddc52,dest,blob)
  assert rd(dest+18800)>>16==v<<8,(v,rd(dest+18800))
print('OK')
# Isolate table setup from the RTOS heap used by the MIDI vector allocator.
u.mem_write(0x401aede8,bytes.fromhex('203c800aaaa04e75'))
call(0x400dc4d0)
assert call(0x400dc0b0,70)==332
assert [call(0x400dc0b0,i) for i in range(32,40)]==[113,114,115,116,117,118,119,121]
for invalid in [0x44494680,0xffffffff,0x4449407f,0x00000001]:
 put(blob,0)
 put(blob+156,invalid)
 put(dest+18800,0x7f000000)
 call(0x400dcd8c,dest+18660,blob,0)
 assert rd(dest+18800)==0
for a in [0x42430000,0x44640000,0x44500000,0x40290000]:
 u.mem_write(a,Path('../benchmarks/op4/hw41/%08x.bin'%a).read_bytes())
ptr=call(env['lfo4_companion'],332)
assert ptr==0x4243325c+119*68,hex(ptr)
c=0x80066000
put(c,0,128,64,2,c+32)
frames=set()
for v in range(128):
 u.mem_write(c+32,bytes(1024))
 call(rd(ptr+32),0,v<<8,c,76,8,0)
 frame=bytes(u.mem_read(c+32,1024))
 assert any(frame)
 frames.add(frame)
print(len(frames),'widget positions')
assert len(frames)>5
print('DIFF PASS')
