from test142 import *
from synth142 import RING
def transit(other):
 x=setup135();acc=[]
 def tap(s,ins):
  if s.pc==0xbe12bf:acc.append(floats(x,s.mem.r(C['buf'])).copy())
 x.s.on_insn=tap;x.s.on_insn_pcs={0xbe12bf}
 seq=[20]*34+[other]*32+[20]*36
 for j,t in enumerate(seq):
  b=min(63,j);f=e.frame(b,n=1,note=57,trig=False)
  f.header(FR.MACHINE,0,t)
  if t in df:
   ctrl=list(df[t])
   if j>=66:ctrl[1:4]=[0,0,0]
   for s,v in zip(dr.slots,ctrl):f.param(0,s,v*256)
  if j in (1,34,66):f.trigger(0,masks=(34,38))
  if j==66:acc.clear()
  x.go(setup(f,b).to_bytes())
  if j in (33,65,66):
   addr=x.r(C['sbase']);print('voice',j,t,hex(addr),x.r(addr+4*28))
  assert not x.r(G.SKIPMASK) and not x.r(G.BLOWN_COUNT)
 out=np.array(acc);assert len(out)>30 and np.isfinite(out).all()
 print('return from',other,'peaks',abs(out[:2]).max(),abs(out[2:14]).max(),abs(out[15:]).max())
 return abs(out[2:]).max()
def many(types,fx,fl):
 x=setup135();cost=[];mask=0;levels=[];maxv=0
 for j in range(96):
  b=min(63,j);f=e.frame(b,n=len(types),note=62,trig=False)
  for lane,t in enumerate(types):
   f.header(FR.MACHINE,lane,t)
   for k,v in zip(dr.slots,df[t]):f.param(lane,k,v*256)
   if fl:
    f.header(FR.FILTER,lane,fl)
    for i,v in enumerate([32,42,72,64,0,0,127,100,72,1,0,127,0,0]):f.param(lane,66+i,v*256)
   if fx:
    fs=[96,99,69,55,23,89,12,127]
    f.put(298+146*lane,fx|((b%8)<<9)|fs[(b+7)%8])
   if j==1 or (j>1 and j%12==lane%12):f.trigger(lane,masks=(34,38))
  cost.append(x.go(setup(f,b).to_bytes())*.00015)
  mask|=x.r(G.SKIPMASK)
  if j>=2:
   m=measure(x);assert len(m)==16;maxv=max(maxv,max(m))
  levels.append(floats(x,0x257ee8,64*len(types)))
  assert np.isfinite(levels[-1]).all() and not x.r(G.BLOWN_COUNT)
 print('mixed',len(types),hex(fx),fl,'mean',np.mean(cost[16:]),'peak',max(cost),'mask',hex(mask),'maxv',maxv,'audio',np.max(np.abs(levels)),flush=True)
 return mask
if __name__=='__main__':
 for t in (21,0,16,18):assert not transit(t)
 for fx,fl in [(0,0),(0x4000,8),(0x6000,9),(0x6080,10),(0x7000,0)]:assert not many([20,21]*8,fx,fl)
 print('PASS change and mixed 16 lanes')
