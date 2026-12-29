"""Exercise the silent fixed point on actual SHARC code, with host input injection only."""
from smoke import *
from dnfw.perc import program as Pr
import candidate124 as fw
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest())
def trial(revision):
 z=Run(revision);data=[];j=None;out=None;hits=0;live=False
 def tap(s,ins):
  nonlocal out,hits,live
  a=s.mem.r(Pr.BUFFERS)
  if s.pc==0xbcf613:
   assert a and not live
   live=True;hits+=1
   for k in range(32):s.mem.w(a+4*k,0)
   if j<64:
    # Start each impulse on a byte-zero ladder, then let it decay.
    if j%2==0:
     for k in range(4):s.mem.w(l.STATE+k*4,0)
     s.mem.w(a+4*(j//2),0x3db2c315)
   elif j<72:
    for k in range(4):s.mem.w(l.STATE+k*4,0)
    if j!=64:s.mem.w(a+124,[0,0x80000000,0x7f800000,0xff800000,0x7fc00000,0xb7800000,0xc1800000,0x40000000][j-64])
   elif j<76:
    for k in range(4):s.mem.w(l.STATE+k*4,0)
    s.mem.w(l.STATE+4*(j-72),0x3b800000)
   elif j==76:
    for k in range(4):s.mem.w(l.STATE+k*4,0)
    s.mem.w(a+124,0x3f400000)
  elif live and s.pc==0xbda195:
   live=False
   out=tuple(s.mem.r(a+4*k)for k in range(32))
 z.s.on_insn=tap;z.s.on_insn_pcs={0xbcf613,0xbda195}
 for j in range(192):
  out=None
  z.go(frame(j,0,10,pars=[100,71,85,72,0,0,22,86,48,1],trig=j in (1,19,64,76)))
  assert out is not None and not live and not z.r(G.SKIPS)
  data.append((out,tuple(z.r(l.STATE+4*k) for k in range(32))))
 assert hits==192
 return data
a=trial(new);b=trial(fw)
for j,(left,right)in enumerate(zip(a,b)):
 assert left==right,(j,[(k,hex(u),hex(v))for k,(u,v)in enumerate(zip(left[0]+left[1],right[0]+right[1]))if u!=v][:3])
 assert np.isfinite(e.as_float(left[0])).all()
assert not any(b[64][0])
assert all(any(b[j][0]) for j in range(64))
assert all(any(b[j][0])for j in range(72,88))
print('ACID silence, every impulse position, 4 independent tails, signed zero, infinities, NaN and nonzero final sample: 192 blocks including whole voice state bit exact PASS')
