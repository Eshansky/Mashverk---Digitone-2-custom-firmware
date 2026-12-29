from bench135 import *
from dnfw.waverider import voice as V
print(hex(V.ENGINE),hex(V.TRACKS))
x=setup135()
def called(s,ins):
 if b in (0,1,2,15):
  print(b,hex(s.pc),*[hex(i) for i in s.px.R[:16]])
x.x.s.on_insn=called;x.x.s.on_insn_pcs={0xb80345}
for b in range(3):play(x,b,[18,19],source=15)
x=setup135()
rows=[]
for b in range(410):
 f=e.frame(b,n=3,note=57)
 for t in range(3):
  f.header(FR.MACHINE,t,19)
  f.param(t,32,15<<11)
  if t==2 and b==1:f.put(34,3);f.put(38,3)
  if t==1:
   f.param(t,85,0)
   if b==78:f.put(36,2)
 x.go(setup(f,b).to_bytes())
 if b in (0,1,2,3,6,12,32,52,75,77,78,79,81,86,89,100,125,158,303,409):
  rows.append(np.array([x.r(a)for a in range(0x24ec00,0x2554b8,4)],np.uint32))
d=np.stack(rows).T.copy()
print('search amp')
for i,v in enumerate(d):
 if 0<v[7]<=0x3f810000 and v[9]!=v[1] and not v[-1] and not v[0] and len(set(v.tolist()))>3:
  print(hex(0x24ec00+i*4),list(np.round(v.view('f')[[0,1,2,3,6,9,10,11,12,16,-1]],5).astype(float)),v[:4])
