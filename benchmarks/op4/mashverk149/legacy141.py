from pathlib import Path
import hashlib,struct,sys,json
from emu import snapshot
from dnfw.firmware.load import load
import unicorn.m68k_const as K
root=Path(__file__).resolve().parent
for folder in [root.parent/'wt140r',root]:
 m,_,_=snapshot.restore(str(folder/'after-resume.snap'))
 u=m.uc
 syx,=list((folder/'stage').glob('*.syx'))
 assert (folder/'cf.bin').read_bytes()==load(syx.read_bytes()).container.find(3).unpack()
 print(folder.name,hashlib.sha256(syx.read_bytes()).hexdigest())
 m.install_isa_patches_scoped((folder/'cf.bin').read_bytes(),0x40000400)
 def read(a,n=4):return int.from_bytes(u.mem_read(a,n),'big')
 def call(addr,*args):
  sp=0x405c5400
  u.reg_write(K.UC_M68K_REG_SR,0x2000)
  u.mem_write(sp,struct.pack('>'+'I'*(1+len(args)),0x40000410,*args))
  u.reg_write(K.UC_M68K_REG_A7,sp)
  u.emu_start(addr,0x40000410,count=5000000)
  assert u.reg_read(K.UC_M68K_REG_PC)==0x40000410
  return u.reg_read(K.UC_M68K_REG_D0)
 app=call(0x4018a97a);kit=read(0x800052a0)
 ui=json.loads((folder/'cf/hw41/symbols.json').read_text())
 for machine,expected in [(17,(64,0)),(18,(0,))]:
  result=[]
  for tr in range(16):
   u.mem_write(0x42431a6c,bytes([tr]))
   a=kit+52+1163*tr
   call(ui['smp_machine_commit'],app+0xf4,tr,machine,1,1)
   assert read(a+222,1)==machine
   v=tuple(read(a+20+k*2,2) for k in ((25,64) if machine==17 else (63,)))
   result.append(v)
  print('new',machine,'on 16 tracks actual raw',result)
  assert result==[tuple(q<<8 for q in expected)]*16
print('PASS native selects neutral on HW140 and HW143 for 16 SPECTRAL plus 16 CYCLE each')
