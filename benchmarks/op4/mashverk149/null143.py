"""Compare the HW142 and HW143 voice streams before shared processing."""
from profile143 import *
from synth143 import tables,LUT,RING
import struct
def verify(t):
 xs=[Run(Old),Run(local127)];captures=[[],[]]
 for x,acc in zip(xs,captures):
  def hook(s,instr,x=x,acc=acc):
   if s.pc==0xbe12bf:acc.append(floats(x,s.mem.r(C['buf'])).copy())
  x.s.on_insn=hook;x.s.on_insn_pcs={0xbe12bf}
 rng=np.random.default_rng(1143);digest=sha256();count=0;comb=set()
 for b in range(144):
  j=min(63,b);f=e.frame(j,n=16,note=57,trig=False)
  for l in range(16):
   f.header(FR.MACHINE,l,t)
   vals=rng.integers(0,32513,size=8)
   if t==21:
    code=16*(b%32)+l
    row=[code%8,code//8%4,code//32%4,code//128]
    vals[1:7]=[((b+l)%8)<<12,((b//2+l//2)%8)<<12,row[1]<<13,row[2]<<13,row[3]<<13,row[0]<<12]
    comb.add(tuple(row))
   elif l<5:vals[6]=[0,32512,32512 if b%2 else 0,1,32511][l]
   if l<2:vals[0]=32512*l
   for k,v in zip(dr.slots,vals):f.param(l,k,int(v))
   if b in (1,45,95,96,107):f.trigger(l,masks=(34,38))
  data=setup(f,j).to_bytes()
  for x,acc in zip(xs,captures):
   acc.clear();x.go(data)
   assert not x.r(G.BLOWN_COUNT) and not x.r(G.SKIPMASK) and not x.r(G.SKIPS)
  assert len(captures[0])==len(captures[1])
  if b>1:assert len(captures[0])==16,(b,len(captures[0]))
  for l,(a,d) in enumerate(zip(*captures)):
   assert a.tobytes()==d.tobytes() and np.isfinite(d).all(),(t,b,l,a,d)
   digest.update(d.tobytes());count+=len(d)
  assert floats(xs[0],0x257ee8,64*16).tobytes()==floats(xs[1],0x257ee8,64*16).tobytes(),(b,'outputs')
 if t==20:assert all(xs[0].r(a)==xs[1].r(a) for a in range(RING,RING+16*2048,4))
 else:assert len(comb)==512
 assert all(xs[1].r(LUT+4*i)==n[0] for i,n in enumerate(struct.iter_unpack('<I',tables())))
 print('PASS identical bits',t,'samples',count,'LOGIC combinations',len(comb),'sha',digest.hexdigest())
for t in (20,21):verify(t)
