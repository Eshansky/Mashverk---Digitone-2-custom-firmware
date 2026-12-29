from bench135 import *
from kernel import sw,M
x=setup135()
def cb(s,*z):
 if s.pc in [sw(SIDE),0x1c1f9f]:
  print('side',hex(s.pc),[(hex(q),[(k,round(float(np.max(abs(floats(x,q+k*256,64)))),6)) for k in [0,1,7]]) for q in (0x257ee8,0x258f68,0x259f68)],'r=',[hex(v) for v in s.px.R[:8]])
for j in range(25):
 if j==24:x.s.on_insn=cb
 play(x,j,[18],tr=[7]*16)
print('frame',hex(M.FRAME))
