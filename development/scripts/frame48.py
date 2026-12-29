"""Read the two interleaved sets of SYN words from a 146-byte track frame.
I1/I3 are scratch until voice state setup. Keep I2 (stock state) intact.
Reserve R7, R8 and R11 until the last control is decoded.
"""
from dnfw.perc import machines as M
def prepare(p):
 assert M.frame_offset(25)==218 and (M.FRAME & 3)==0
 p.iconst(12,M.FRAME+216);p.iop(0,12,'+',10)
 p.iconst(12,2);p.iop(1,12,'+',0)
 p.iconst(12,-4)
 for r,i in [(0,1),(1,3)]:
  p.iop(2,r,'AND',12);p.seti(i,2)
 p.iconst(12,2);p.iop(8,0,'AND',12)
 p.lsh(8,8,3);p.iconst(12,-16);p.iop(11,8,'+',12)
 p.iconst(12,0);p.iop(8,12,'-',8);p.iconst(7,65535)
def fetch(p,slot):
 assert 25<=slot<=64 and M.frame_offset(slot)==168+2*slot
 odd=slot&1
 p.ldi(4,(slot-24)//2,3 if odd else 1)
 shift=11 if odd else 8
 p.e(f'R4 = LSHIFT R4 BY R{shift};')
 if p.run:p.setR(4,p.r[4] >> ((-p.r[shift])&31))
 p.iop(4,4,'AND',7)
