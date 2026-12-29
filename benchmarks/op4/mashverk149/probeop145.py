from bench144 import *
from timed117 import tc
x=runner(local127)
for j in range(12):x.go(packet144(6,j,16,10,0x6000))
def hook(s,op):
 print(hex(s.pc),[hex(k)for k in map(int,s.I[:6])],tc.lib.hits114(4),tc.lib.hits114(5),s.icount)
x.s.on_insn=hook;x.s.on_insn_pcs={0xbe7651,0xbe849d,0x1c1fef}
x.go(packet144(6,12,16,10,0x6000))
