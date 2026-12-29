"""EP-73. Three damped complex modes, energy exchange between tine and tonebar.
The velocity of the strike is latched. Ordinary voice level and release stay in AMP.
"""
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import frame48,drum_layout as layout
def render(p,L,trim=1.0):
 C=L.C;a=dsp.MNM_RENDER_DM;f=p.fop
 def c(r,op,x):p.fconst(12,x);f(r,r,op,12)
 def get(r,k):p.ld(r,a+4*k)
 def put(k,r):p.st(a+4*k,r)
 def m(r,op,k):get(12,k);f(r,r,op,12)
 def read(r,k):p.ldi(r,k,3)
 def save(k,r):p.sti(k,3,r)
 def reed(fn,other=None):
  get(0,1);p.ifz(0,'NE',fn,other)
 p.ld(9,C['t']);P.t146(p,10,9)
 import retrigger91
 retrigger91.prepare(p,L,11)
 for j,slot in enumerate(layout.slots[:16]):
  frame48.fetch(p,slot)
  p.iconst(12,32512);p.iop(4,4,'MIN',12)
  if j==1:p.lsh(4,4,-14)
  else:
   p.iconst(12,-8);p.float_(4,4,12)
   if not j:c(4,'-',64)
   elif j==8:c(4,'-',64);c(4,'*',1/64)
   else:c(4,'*',1/127)
  put(j,4)
 retrigger91.commit(p,L,layout.slots[:16])
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12)
 def reset():
  p.iconst(4,0)
  for j in range(14):save(j,4)
  p.iconst(4,11);M.vs(p,'on',4)
  p.iconst(4,0x195ac2b);p.iop(4,9,'+',4);save(10,4)
 M.v(p,0,'on');p.iconst(12,11);p.if_(0,'NE',12,reset,kind='i')
 p.ldi(0,retrigger91.KEYUP,2)
 def off():
  read(0,7)
  p.ifz(0,'EQ',lambda:(p.fconst(4,1),save(12,4),p.iconst(4,1),save(7,4)))
 p.ifz(0,'NE',off)
 def hit():
  p.iconst(4,0)
  for k in (0,2,3,4,7,9,12,13):save(k,4)
  p.fconst(4,1);save(1,4);save(5,4);save(6,4)
  p.iconst(4,1);save(11,4)
  p.ldi(4,retrigger91.STRIKE,2)
  p.iconst(12,-8);p.float_(4,4,12);c(4,'*',1/127);c(4,'MIN',1);save(8,4)
 p.ld(0,C['trig']);p.ifz(0,'NE',hit)
 p.ld(0,C['buf']);p.seti(4,0)
 def silent():
  p.iconst(4,0);p.loop_r(9,32,lambda:p.stpost(4,4))
 def live():
  # Effective hammer hardness. VEL=0 uses a fixed mezzo-forte strike.
  read(4,8);c(4,'-',.62);m(4,'*',7);c(4,'*',.95);m(4,'+',2);c(4,'MIN',1);c(4,'MAX',0);put(16,4)
  p.ld(4,C['lev']);m(4,'+',0);c(4,'-',69);c(4,'*',1/12);M.exp2(p,L,4,4)
  c(4,'*',440/48000);c(4,'MAX',.0001);c(4,'MIN',.145);put(17,4)
  # Mode frequencies and anti-alias rolloff for high notes.
  get(4,11);c(4,'*',.009);c(4,'+',1.0003);m(4,'*',17);put(18,4)
  get(4,11);c(4,'*',1.25)
  reed(lambda:c(4,'+',2.15),lambda:c(4,'+',5.45))
  m(4,'*',17);put(19,4);c(4,'*',-9);c(4,'+',3.65);c(4,'MAX',0);c(4,'MIN',1);put(20,4)
  # DEC sets the ring time. On key-up DAMP adds damping to every mode.
  get(4,6);c(4,'*',-6);M.exp2(p,L,4,4);c(4,'*',.00052)
  read(0,7)
  def damp():
   get(5,12);f(5,5,'*',5);c(5,'*',.008);c(5,'+',.00028);f(4,4,'+',5)
  p.ifz(0,'NE',damp);put(21,4)
  for i in range(3):
   get(4,17+i);c(4,'MIN',.41);M.sin_(p,L,5,4);get(4,17+i);c(4,'MIN',.41);c(4,'+',.25);M.sin_(p,L,6,4)
   # Normalize the interpolated unit vector before setting radius.
   f(4,5,'*',5);f(7,6,'*',6);f(4,4,'+',7);c(4,'*',-.5);c(4,'+',1.5)
   get(7,21);c(7,'*',(-1,-.60,-3)[i]);c(7,'+',1)
   if i==2:c(7,'-',.00025)
   f(4,4,'*',7);f(5,5,'*',4);f(6,6,'*',4);put(22+2*i,5);put(23+2*i,6)
  get(4,5);c(4,'*',.00045);put(28,4)
  get(4,4);c(4,'*',.65);c(4,'+',.42);put(29,4)
  get(4,10);m(4,'*',20);get(5,16);f(5,5,'*',5);c(5,'*',.70);c(5,'+',.035);f(4,4,'*',5);put(30,4)
  get(4,9);c(4,'*',1.5);c(4,'+',.58);put(31,4)
  get(4,8);c(4,'*',.42);reed(lambda:c(4,'+',.31),lambda:c(4,'+',.06));put(32,4)
  get(4,14);get(5,16);c(5,'*',1.5);c(5,'+',.055);f(4,4,'*',5);reed(lambda:c(4,'*',1.42));put(33,4)
  get(4,16);c(4,'*',-.017);c(4,'+',.996);put(34,4)
  get(4,16);c(4,'+',.22);m(4,'*',3);c(4,'*',.55);put(35,4)
  get(4,5);c(4,'*',.90);put(36,4)
  for i in range(6):read(4+i,i)
  read(10,6);read(11,10);read(13,9);read(14,12);read(15,13)
  def sample():
   for i in range(3):
    x=4+2*i;y=x+1
    get(2,22+2*i);get(12,23+2*i)
    f(0,x,'*',12);f(1,y,'*',2);f(0,0,'+',1)
    f(1,y,'*',12);f(2,x,'*',2);f(y,1,'-',2);p.fpass(x,0)
   # Weak, reciprocal coupling. Coupling cannot exceed 0.00045 per sample.
   get(2,28)
   for x,y in ((4,6),(5,7)):
    f(0,x,'*',2);f(1,y,'*',2);f(x,x,'-',1);f(y,y,'+',0)
   get(0,29);f(0,0,'*',4);get(1,36);f(1,1,'*',6);f(0,0,'+',1)
   get(1,30);f(1,1,'*',8);f(0,0,'+',1)
   # Pickup distance, asymmetry and velocity-dependent saturation.
   m(0,'*',31);c(0,'MAX',-1.6);c(0,'MIN',1.6)
   f(1,0,'*',0);m(1,'*',32);f(0,0,'+',1)
   get(1,33);f(1,1,'*',10);m(1,'+',33);c(1,'+',1);f(0,0,'*',1)
   c(0,'MAX',-1.5);c(0,'MIN',1.5)
   f(1,0,'*',0);f(1,1,'*',0);c(1,'*',.145);f(0,0,'-',1)
   for sh in (13,-17,5):p.lsh(1,11,sh);p.xor(11,11,1,12)
   p.iconst(12,-31);p.float_(1,11,12);f(2,1,'-',15);c(2,'*',.36);f(15,15,'+',2)
   get(1,35);f(1,1,'*',10);get(2,13);f(2,2,'*',14);c(2,'*',.30);f(1,1,'+',2)
   f(1,1,'*',15);f(0,0,'+',1);m(10,'*',34);c(14,'*',.991)
   f(0,0,'-',13) # DC blocker
   p.fconst(12,.0015);f(1,0,'*',12);f(13,13,'+',1)
   m(0,'*',15);c(0,'*',.54*trim);c(0,'MIN',.94);c(0,'MAX',-.94);p.stpost(4,0)
  p.loop_r(3,32,sample)
  for i in range(6):save(i,4+i)
  save(6,10);save(10,11);save(9,13);save(12,14);save(13,15)
 read(0,11);p.ifz(0,'EQ',silent,live)
 p.ld(0,C['sbase']);p.seti(2,0)
