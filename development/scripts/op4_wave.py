"""Wave selector. R4 in cycles -> F4 amplitude, I3 points to voice, F10 holds sum."""
from dnfw.perc import machines as M

def oscillator(p,L,i,selector):
 def choose(n,yes,no):
  p.iconst(12,n)
  p.if_(8,'EQ',12,yes,no,kind='i')
 def sine(): M.sin_(p,L,4,4,wrap=True)
 def half():
  sine();p.fconst(12,0);p.fop(4,4,'MAX',12)
 def absolute():
  p.fconst(12,0);p.fop(5,12,'-',4);p.fop(4,4,'MAX',5)
 def rectified():
  sine();absolute()
 def saw():
  p.fconst(12,2);p.fop(4,4,'*',12);p.fconst(12,1);p.fop(4,4,'-',12)
 def tri():
  saw();absolute();p.fconst(12,2);p.fop(4,4,'*',12);p.fconst(12,1);p.fop(4,12,'-',4)
 def pulse(width):
  p.fconst(12,width);p.if_(4,'LT',12,lambda:p.fconst(4,1),lambda:p.fconst(4,-1))
 def pink():
  p.fconst(12,.1848);p.fop(7,4,'*',12)
  for k,(a,b) in enumerate(((.99765,.099046),(.963,.2965164),(.57,1.05269))):
   pos=32+3*i+k
   p.ldi(5,pos,3);p.fconst(12,a);p.fop(5,5,'*',12)
   p.fconst(12,b);p.fop(6,4,'*',12);p.fop(5,5,'+',6);p.sti(pos,3,5);p.fop(7,7,'+',5)
  p.fconst(12,.23);p.fop(4,7,'*',12)
  p.fconst(12,-1);p.fop(4,4,'MAX',12);p.fconst(12,1);p.fop(4,4,'MIN',12)
 def noise():
  p.ldi(4,28,3)
  for shift in (13,-17,5):
   p.lsh(5,4,shift);p.xor(4,4,5,12)
  p.sti(28,3,4);p.iconst(12,-31);p.float_(4,4,12)
  p.iconst(12,9);p.if_(8,'EQ',12,pink,kind='i')
 def other():
  M.frac(p,4)
  def pulses():
   choose(3,lambda:pulse(.5),lambda:choose(6,lambda:pulse(.25),lambda:choose(7,lambda:pulse(.125),noise)))
  choose(1,tri,lambda:choose(2,saw,pulses))
 p.ld(8,selector)
 choose(0,sine,lambda:choose(4,half,lambda:choose(5,rectified,other)))
