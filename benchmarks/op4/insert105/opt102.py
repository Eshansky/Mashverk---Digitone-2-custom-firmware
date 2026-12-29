"""Emit SHARC code for Frequency Shift. Do not reassociate FP ops."""
def shift(g,AP,SAVE,TAB):
 e=g.e;f=g.fop;c=g.iconst;fc=g.fconst
 scratch=SAVE+64
 # Keep the voice index and active flag outside the two sample loops.
 g.st(SAVE+40,1);g.st(SAVE+44,4);g.st(SAVE+48,9);g.st(SAVE+52,11)
 def begin(lane):
  for j in range(6):g.ldi(j,2*j+lane,2)
  def init():
   for j in range(6):c(j,0)
  g.ifz(11,'EQ',init)
 def end(lane):
  for j in range(6):g.sti(2*j+lane,2,j)
 def clean(mask):
  e('R6 = DM(I4,M6);')
  if mask==12:c(12,0x7f800000)
  g.iop(7,6,'AND',mask);e(f'COMP(R7,R{mask});');e('IF EQ R6 = R6 - R6;')
 def cascade(lane):
  src=6
  for j in range(6):
   dst=13-src
   k=12 if lane else 9+j
   if lane:fc(k,AP[2*j+1])
   f(dst,src,'*',k);f(dst,dst,'+',j);f(8,dst,'*',k)
   if j==5 and lane:e('F5 = F7 - F8, R7 = DM(I1,M6);')
   else:f(j,src,'-',8)
   src=dst
 # First chain. Six constant coefficients and six delays fit in registers.
 c(0,scratch);g.seti(1,0)
 begin(0)
 for j in range(6):fc(9+j,AP[2*j])
 c(15,0x7f800000)
 e('LCNTR = 32, DO phaseend0 UNTIL LCE;')
 clean(15);cascade(0)
 g.raw('phaseend0:');g.stpost(1,6);end(0)
 # Set up the quadrature oscillator and exactly the HW101 ramp.
 e('I4 = I5;')
 c(0,scratch);g.seti(1,0)
 g.ld(1,SAVE+40);g.ld(4,SAVE+44);g.ld(9,SAVE+48);g.ld(11,SAVE+52)
 c(12,255);g.iop(0,1,'AND',12);g.lsh(0,0,3);c(12,TAB);g.iop(0,12,'+',0);g.seti(0,0)
 g.ldi(10,0,0);g.ldi(13,1,0)
 c(0,0);g.float_(4,4,0);fc(12,1/127);f(4,4,'*',12)
 g.ldi(6,12,2);g.ldi(7,13,2);g.ldi(8,14,2)
 def fresh():
  fc(6,1.0);c(7,0);c(8,0)
  g.ld(0,0x25c48c+32);g.lsh(0,0,-16);c(2,1)
  e("R2 = LSHIFT R2 BY R9;");g.iop(0,0,'AND',2);g.ifz(0,'NE',lambda:g.ipass(8,4))
 g.ifz(11,'EQ',fresh)
 g.sti(14,2,4)
 f(14,4,'-',8);fc(12,1/32);f(14,14,'*',12)
 begin(1)
 g.ipass(9,6);g.ipass(15,7);g.ipass(11,8)
 # Second chain goes straight into the mixer. I0 is a local copy of the
 # dry input. The last state update loads the other branch into R7.
 e('LCNTR = 32, DO shiftend UNTIL LCE;')
 clean(12);g.seti(0,6);cascade(1)
 f(7,7,'*',15);f(6,6,'*',9);f(6,6,'-',7)
 e('R8 = I0;');f(11,11,'+',14)
 f(6,6,'-',8);f(6,6,'*',11);f(6,6,'+',8)
 e('F7 = F9 * F10, DM(I5,M6) = R6;')
 f(6,15,'*',13);f(8,9,'*',13);f(15,15,'*',10);f(9,7,'-',6)
 g.raw('shiftend:');f(15,15,'+',8)
 end(1);g.ipass(6,9);g.ipass(7,15);g.ld(9,SAVE+48)
