from bench144 import *
x=runner(local127)
def hook(s,op):
 if int(s.I[3])==0x2e5600:
  print(j,[x.r(0x2e5400+4*k)for k in [0,100,101,102,103]],floats(x,0x2e5400+4*41,7))
x.s.on_insn=hook;x.s.on_insn_pcs={0xbe7651}
for j in range(5):x.go(packet144(6,j,16,10,0x6000))
