import emu_boot_check as b
from pathlib import Path
from dnfw.firmware.load import load
from unicorn import UC_HOOK_CODE
stock=Path('../firmware/cache/dn2.syx').resolve()
img=load(stock.read_bytes()).container.find(3).unpack()
at=b.found(b.symbols.resolve(img).panel_diff,img)
def begin(m):
 def snap(uc,*args):
  for addr,size in ((0x42430000,0x10000),(0x44640000,0x40000),(0x44500000,0x20000),(0x40290000,0x10000)):
   Path('../benchmarks/op4/hw24/%08x.bin'%addr).write_bytes(uc.mem_read(addr,size))
  print('stock graphics captured')
  uc.emu_stop()
 m.uc.hook_add(UC_HOOK_CODE,snap,begin=at,end=at)
b.quickboot.run(str(stock),img,limit=450000000,machine_out={},pre_start=begin)
