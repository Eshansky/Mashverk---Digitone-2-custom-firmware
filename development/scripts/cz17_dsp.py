"""CZ phase distortion using the existing shared renderer, not the legacy machine slot."""
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import cz17_layout as z
def render(p,L,bank,trim=1.0):
 C=L.C;a=dsp.MNM_RENDER_DM
 def get(r,k):p.ld(r,a+4*k)
 def put(k,r):p.st(a+4*k,r)
 def read(r,k):p.ldi(r,k,3)
 def save(k,r):p.sti(k,3,r)
 f=p.fop
 def c(r,op,x):p.fconst(12,x);f(r,r,op,12)
 def m(r,op,k):get(12,k);f(r,r,op,12)
 def ic(r,op,x):p.iconst(12,x);p.iop(r,12,op,r) if op=='+' else p.iop(r,r,op,12)
 def test(r,cond,x,yes,no=None):
  p.iconst(12,x);p.if_(r,cond,12,yes,no,kind='i')
 def eq(k,x,fn):get(0,k);test(0,'EQ',x,fn)
 def index(r,base,shift=2):
  p.lsh(1,r,shift);p.iconst(12,base);p.iop(1,12,'+',1);p.seti(1,1)
 p.ld(9,C['t']);P.t146(p,10,9)
 import frame48
 import retrigger91
 retrigger91.prepare(p,L,5)
 for j,slot in enumerate(z.slots):
  frame48.fetch(p,slot);p.lsh(4,4,-8)
  if z.lo[j]:ic(4,'+',-z.lo[j]);ic(4,'MAX',0)
  ic(4,'MIN',z.span[j])
  p.iconst(12,0);p.float_(4,4,12)
  if z.top[j]!=z.span[j]:
   c(4,'*',z.top[j]/z.span[j]);c(4,'+',.5);p.trunc(4,4)
   if j>=4 and j<=6 or j>=16:p.iconst(12,0);p.float_(4,4,12)
  elif j in (2,3,12,13):p.trunc(4,4)
  if j==7:c(4,'*',1/127)
  put(j,4)
 retrigger91.commit(p,L,z.slots)
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12)
 def reset():
  p.iconst(4,0)
  for k in range(14):save(k,4)
  p.iconst(4,5);M.vs(p,'on',4);p.iconst(4,0x195ac2b);save(10,4)
 M.v(p,0,'on');test(0,'NE',5,reset)
 p.ldi(0,retrigger91.KEYUP,2)
 def release():
  p.iconst(4,1);save(11,4)
  for i in range(2):
   get(4,14+i);ic(4,'MIN',5);read(5,6+i);p.iop(4,4,'MAX',5);save(6+i,4)
 p.ifz(0,'NE',release)
 p.ld(0,C['trig']);p.ifz(0,'NE',lambda:(reset(),p.iconst(4,1),save(8,4)))
 # Scratch 40..51 rates, 52..63 levels, 64..67 pairs, 68..69 inc, 70..71 depth.
 for i in range(2):
  for k,j in enumerate(z.env(i)):
   get(4,j);p.trunc(4,4);ic(4,'MIN',99);index(4,bank+264);p.ldi(4,0,1);put(40+i*6+k,4)
   get(4,j+4);c(4,'*',1/99);put(52+i*6+k,4)
  get(4,i);index(4,bank,3)
  for k in (0,1):p.ldi(4,k,1);put(64+2*i+k,4)
  p.ld(4,C['lev']);m(4,'+',4);c(4,'-',24)
  if i:
   m(4,'+',5);c(4,'-',36);get(5,6);c(5,'-',60);c(5,'*',.01);f(4,4,'+',5)
  def follow():
   p.fpass(5,4);c(5,'-',36);c(5,'MAX',0);c(5,'MIN',96);c(5,'*',-.6/96);c(5,'+',1)
  p.fconst(5,1);eq(12+i,1,follow)
  m(5,'*',8+i);c(5,'*',1/127);put(70+i,5)
  c(4,'-',69);c(4,'*',1/12);M.exp2(p,L,4,4);c(4,'*',440/48000);c(4,'MIN',.46);put(68+i,4)
  get(4,10+i);c(4,'*',.36/127*trim);put(72+i,4)
 # A+A clones line A's shape and contour, preserving B's pitch and level.
 def twin():
  for k in (64,65):get(4,k);put(k+2,4)
 eq(2,2,twin)
 # Per-voice scratch expires after 32 samples. Refill on every block
 # (even on a held note), an envelope transition or a phase wrap.
 def stage(i):
  read(8,6+i);ic(8,'MAX',0);ic(8,'MIN',5);index(8,a+4*(40+6*i))
  p.ldi(4,0,1);p.ldi(5,12,1);put(78+i,4);put(80+i,5)
  ic(8,'+',1);ic(8,'MIN',5);get(4,14+i);read(0,11)
  p.ifz(0,'NE',lambda:p.iconst(4,-1))
  # A blocked transition remains blocked until the next control block.
  p.if_(8,'EQ',4,lambda:p.iconst(8,0),kind='i')
  read(0,6+i);p.if_(8,'EQ',0,lambda:p.iconst(8,0),kind='i')
  put(82+i,8)
 def shape(i):
  read(0,2+i);ic(0,'AND',1);index(0,a+4*(64+2*i));p.ldi(8,0,1);put(84+i,8)
 for i in range(2):stage(i);shape(i)
 def envelope(i):
  get(4,78+i);get(5,80+i);read(6,4+i)
  f(7,5,'-',6);f(7,7,'MIN',4);c(4,'*',-1);f(7,7,'MAX',4);f(6,6,'+',7)
  save(4+i,6)
  def reached():
   get(8,82+i)
   p.ifz(8,'NE',lambda:(save(6+i,8),stage(i)))
  p.if_(6,'EQ',5,reached)
  m(6,'*',70+i);c(6,'MIN',1);c(6,'MAX',0);put(74+i,6)
 # Input phase F4, DCW F5, wave R8, output F6. Mirror dnfw.cz.live.wave.
 def osc(i):
  read(4,i);get(5,74+i)
  if i:
   test(10,'EQ',2,lambda:get(5,74))
   # Signed line A before LEVA, including in B-only mode. Bound B DCW
   # before the waveform's reciprocal and window calculations.
   get(7,76);m(7,'*',7);f(5,5,'+',7);c(5,'MAX',0);c(5,'MIN',1)
  get(8,84+i)
  def width():
   p.fpass(7,5);c(7,'*',-.49);c(7,'+',.5)
  def saw():
   width()
   def up():M._recip_inline(p,6,7,13);f(6,6,'*',4);c(6,'*',.5)
   def down():
    f(6,4,'-',7);p.fconst(12,1);f(7,12,'-',7);M._recip_inline(p,14,7,13);f(6,6,'*',14);c(6,'*',.5);c(6,'+',.5)
   p.if_(4,'LT',7,up,down)
  def square():
   width();M._recip_inline(p,6,7,13);p.fpass(7,4);p.fconst(12,.5);p.if_(7,'GE',12,lambda:c(7,'-',.5))
   f(6,6,'*',7);c(6,'MIN',1);c(6,'*',.5);p.fconst(12,.5);p.if_(4,'GE',12,lambda:c(6,'+',.5))
  def pulse():
   p.fpass(7,5);c(7,'*',-.95);c(7,'+',1);M._recip_inline(p,6,7,13);f(6,6,'*',4);c(6,'MIN',1)
  def double():
   p.fconst(12,1);f(6,12,'-',4);f(6,6,'MIN',4);f(6,6,'*',5);f(6,6,'+',4)
  def sp():
   p.fpass(6,4);p.fconst(12,.05)
   p.if_(4,'LT',12,lambda:c(6,'*',10),lambda:(c(6,'*',1/.9),c(6,'+',4/9),c(6,'MIN',1)))
   f(6,6,'-',4);f(6,6,'*',5);f(6,6,'+',4)
  def normal():
   test(8,'LT',2,lambda:test(8,'EQ',0,saw,square),lambda:test(8,'EQ',2,pulse,lambda:test(8,'EQ',3,double,sp)))
  def res():
   p.fpass(6,5);c(6,'*',15);c(6,'+',1);f(6,6,'*',4)
  test(8,'LT',5,normal,res)
  c(6,'+',.25);M.frac(p,6);M.interp(p,6,6,L.sin,255.999,256.);c(6,'*',-1)
  def window():
   p.fconst(12,1);f(7,12,'-',4)
   test(8,'EQ',6,lambda:(f(7,7,'MIN',4),c(7,'*',2)))
   test(8,'EQ',7,lambda:(c(7,'*',2),c(7,'MIN',1)))
   c(6,'+',1);f(6,6,'*',7);c(6,'-',1)
  test(8,'GE',5,window)
  put(76+i,6);get(7,68+i)
  if i:
   def noise():
    read(0,10)
    for shift in (13,-17,5):p.lsh(1,0,shift);p.xor(0,0,1,12)
    save(10,0);p.iconst(12,-31);p.float_(5,0,12);c(5,'*',.8);c(5,'+',1);f(7,7,'*',5);c(7,'MIN',.48)
   test(10,'EQ',3,lambda:test(11,'EQ',2,noise))
  f(4,4,'+',7)
  def wrap():
   c(4,'-',1);read(0,2+i);p.iconst(12,1);p.iop(0,12,'-',0);save(2+i,0);shape(i)
  p.fconst(12,1);p.if_(4,'GE',12,wrap);save(i,4)
 p.ld(0,C['buf']);p.seti(4,0)
 def sample():
  for i in range(2):envelope(i);osc(i)
  get(4,76);get(5,77);test(10,'EQ',3,lambda:test(11,'EQ',1,lambda:f(5,5,'*',4)))
  test(10,'EQ',0,lambda:p.fconst(5,0));test(10,'EQ',1,lambda:p.fconst(4,0))
  m(4,'*',72);m(5,'*',73);f(4,4,'+',5)
  read(5,9);f(4,4,'-',5);p.fpass(6,4);c(6,'*',.002);f(5,5,'+',6);save(9,5)
  read(0,8);p.ifz(0,'EQ',lambda:p.fconst(4,0));p.stpost(4,4)
 # The two mode selectors are constant over the 32-sample block.
 get(10,2);get(11,3)
 p.loop_r(9,32,sample)
