"""SHARC block paths for the private 32-sample windows of Reverse."""
from opt101 import audio
def emit(g):
 e=g.e;f=g.fop;c=g.iconst;fc=g.fconst;i=g.iop
 L=lambda d,k:g.ldi(d,k,2)
 T=lambda k,r:g.sti(k,2,r)
 # R14 and R13 loaded by caller.
 # Put the address operand high for integer ADD. R9 was already saved by the dispatcher.
 g.ipass(0,9);g.ipass(9,6);g.ipass(6,0)
 # If either endpoint falls outside the slice use the exact sample-by-sample path.
 # The signed range of phase + 32*step fits comfortably in i32 even at 1023 blocks.
 g.lsh(12,8,5);i(0,12,'+',3);g.jump('LT','seam')
 e('COMP(R0,R10);');g.jump('GE','seam')
 # Exact integral positions are safe even on the last sample.
 i(1,3,'OR',8);c(12,16383);i(1,1,'AND',12);g.jump('EQ','on_grid')
 # Fractional path needs the following sample for every interpolation.
 c(12,16384);i(1,10,'-',12)
 for v in (3,0):
  e(f'COMP(R{v},R1);');g.jump('GE','seam')
 g.jump('','in_grid')
 def blend(wrap):
  fc(12,1);f(14,14,'MIN',12)
  f(0,0,'-',13);f(0,0,'*',14);f(13,13,'+',0)
  f(0,13,'-',15);f(0,0,'*',11);f(15,15,'+',0)
  f(0,15,'*',6);f(0,0,'+',5)
  fc(12,2);e('F0 = CLIP F0 BY F12;')
  g.stpost(3,0)
  i(3,8,'+',3)
  if wrap:
   e('COMP(R3,R10);');g.jump('LT','less_end')
   i(3,3,'-',10);c(14,0);g.jump('','in_bounds')
   g.place('less_end');g.ipass(3,3);g.jump('GE','in_bounds')
   i(3,10,'+',3);c(14,0);g.place('in_bounds')
   L(0,21);L(1,19);f(1,1,'+',0);T(19,1)
  else:
   f(2,2,'+',10)
  f(0,13,'-',5);f(0,0,'*',1 if wrap else 2);f(0,0,'+',5)
 def interior(grid):
  # Same state and wet recurrence in all kernels. No rounding of fractional speed.
  tag=('whole' if grid else 'frac')+'_reverse'
  g.place(tag)
  if not grid:c(4,-14)
  L(2,19);L(10,21)
  e(f'LCNTR = 32, DO {tag}_end UNTIL LCE;')
  audio(g)
  g.lsh(0,3,-14);g.lsh(0,0,2);i(0,9,'+',0);g.seti(1,0)
  if grid:
   e('F14 = F14 + F7, R0 = DM(0, I1);')
  else:
   c(12,16383);i(12,3,'AND',12);g.float_(12,12,4)
   g.ldi(1,0,1);e('F14 = F14 + F7, R0 = DM(1, I1);')
   f(0,0,'-',1);f(0,0,'*',12);f(0,0,'+',1)
  blend(False)
  g.raw(tag+'_end:');g.stpost(5,0);g.jump('','save_bank')
 for grid in [True,False]:
  g.place('on_grid' if grid else 'in_grid')
  interior(grid)
 # Wraps and the fractional last tap. No guard samples in DDR are needed.
 g.place('seam')
 e('LCNTR = 32, DO crossend UNTIL LCE;')
 audio(g)
 g.lsh(0,3,-14);g.lsh(1,0,2);i(1,9,'+',1);g.seti(1,1);g.ldi(1,0,1)
 g.inc(0);e('COMP(R0,R4);');e('IF GE R0 = R0 - R0;')
 g.lsh(0,0,2);i(0,9,'+',0);g.seti(1,0)
 c(12,16383);i(12,3,'AND',12);c(2,-14);g.float_(12,12,2)
 e('F14 = F14 + F7, R0 = DM(0, I1);')
 f(0,0,'-',1);f(0,0,'*',12);f(0,0,'+',1)
 blend(True)
 g.raw('crossend:');g.stpost(5,0)
 g.place('save_bank')
 T(31,13);T(34,14);T(23,3);T(27,15)
 L(2,22);L(4,26)
