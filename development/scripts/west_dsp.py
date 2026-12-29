"""WEST complex oscillator, separate audio/control modulator."""
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import west_layout as sc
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
 def fl(r):p.iconst(12,0);p.float_(r,r,12)
 def test(r,cond,x,yes,no=None):
  p.iconst(12,x);p.if_(r,cond,12,yes,no,kind='i')
 def yes(j,cb,no=None):get(0,j);test(0,'NE',0,cb,no)
 p.ld(9,C['t']);P.t146(p,10,9)
 import frame48
 frame48.prepare(p)
 for j,slot in enumerate(sc.slots):
  frame48.fetch(p,slot);ic(4,'MIN',32512)
  if not j:p.iconst(12,-8);p.float_(4,4,12);c(4,'-',64)
  else:
   p.lsh(4,4,-8)
   fl(4)
   if j>=16:
    c(4,'MIN',sc.span[j])
    if j in (22,30):
     # Same integer thresholds as scdecode. Separate code points preserve HW45 locks.
     p.fconst(12,117)
     def upper():
      c(4,'-',114);c(4,'*',1/3);c(4,'+',10.001)
     p.if_(4,'GE',12,upper,lambda:(c(4,'*',11/127),c(4,'+',.5)))
     p.trunc(4,4)
    elif sc.top[j]<127:
     if sc.span[j]!=sc.top[j]:c(4,'*',sc.top[j]/sc.span[j]);c(4,'+',.5)
     p.trunc(4,4)
    elif j in (18,23,26,31):c(4,'-',64);c(4,'*',1/64)
    else:c(4,'*',1/127)
   elif j in (1,10,11):
    c(4,'*',sc.top[j]/127);c(4,'+',.5);p.trunc(4,4)
   elif j==8:c(4,'+',1);c(4,'*',.25)
   elif j in (2,4,9):c(4,'-',64);c(4,'*',{2:1/16,4:1/64,9:1/1200}[j])
   else:
    c(4,'*',1/127)
    if j in (12,14):f(4,4,'*',4)
    if j==12:c(4,'*',5)
    if j==14:c(4,'*',6)
    if j==3:c(4,'*',6)
    if j==5:c(4,'*',.5)
  put(j,4)
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(14,11,'+',12);p.seti(3,14)
 def fresh():
  p.iconst(4,0)
  for k in (*range(10),11,12):save(k,4)
  p.ld(0,C['t']);p.lsh(0,0,20);ic(0,'+',0x3c6ef35f);save(10,0)
  p.iconst(4,7);M.vs(p,'on',4)
 M.v(p,0,'on');test(0,'NE',7,fresh)
 import west_retrigger90
 west_retrigger90.emit(p,C,a)
 def trigger():
  p.iconst(4,0);save(0,4);save(2,4)
  p.iconst(4,1);save(1,4)
 p.ld(0,C['trig']);p.ifz(0,'NE',trigger)
 p.ld(0,C['buf']);p.seti(4,0)
 def silent():
  p.iconst(4,0);p.loop_r(9,32,lambda:p.stpost(4,4))
 def live():
  import west_motion
  west_motion.emit(p,L,a)
  p.ld(4,C['lev']);m(4,'+',0);c(4,'-',69);c(4,'*',1/12);M.exp2(p,L,4,4)
  c(4,'*',440/48000);c(4,'MIN',.45);p.fpass(6,4)
  get(7,9);M.exp2(p,L,7,7);m(7,'*',8);f(7,7,'*',6)
  yes(11,lambda:c(7,'*',1/64));c(7,'MIN',.45)
  for r,j in ((10,1),(11,10)):
   get(0,j);p.lsh(r,0,9);p.lsh(0,0,2);p.iop(r,r,'+',0);ic(r,'+',sc.BANK)
   for h in (16,8,4,2):
    p.fconst(12,.37/h);p.if_(r-4,'GT',12,lambda:ic(r,'+',4*516))
  read(4,0);read(5,2);read(13,3)
  get(14,12);f(14,14,'*',6)
  get(15,13)
  def lookup(base):
   c(0,'*',128);c(0,'MIN',127.99998);p.trunc(1,0);p.iconst(12,0);p.float_(2,1,12)
   f(0,0,'-',2);p.lsh(1,1,2);p.iop(1,base,'+',1);p.seti(1,1)
   p.ldi(1,0,1);p.ldi(2,1,1);f(2,2,'-',1);f(2,2,'*',0);f(0,1,'+',2)
  def sample():
   p.fpass(0,5);lookup(11);p.fpass(8,0)
   # Phase curvature preserves both cycle boundaries.
   p.fconst(12,1);f(0,12,'-',4);f(0,0,'*',4);m(0,'*',2);f(0,0,'+',4)
   c(0,'MAX',0);lookup(10);p.fpass(3,0)
   # Triangle transfer with bias, rounded peaks, parallel dry path.
   p.fpass(1,8);m(1,'*',14);m(1,'+',3);c(1,'MAX',0)
   m(0,'+',4);f(0,0,'*',1);f(0,0,'+',3)
   c(0,'+',33);c(0,'*',.25);p.trunc(1,0);fl(1);f(0,0,'-',1);c(0,'*',4);c(0,'-',2)
   ic(0,'AND',0x7fffffff);p.fconst(12,1);f(0,12,'-',0)
   f(1,0,'*',0);f(1,12,'-',1);m(1,'*',5);f(1,1,'*',0);f(0,0,'+',1)
   f(0,0,'-',3);m(0,'*',6);f(0,0,'+',3)
   # AM centre = unipolar, maximum = balanced ring modulation.
   f(1,8,'*',15);f(1,1,'-',15);c(1,'+',1)
   f(0,0,'*',1);m(0,'*',7);p.fpass(1,8);m(1,'*',15);f(0,0,'+',1);c(0,'*',.52*trim)
   f(0,0,'-',13);p.fconst(12,.001);f(1,0,'*',12);f(13,13,'+',1)
   c(0,'MAX',-.95);c(0,'MIN',.95);p.stpost(4,0)
   f(0,8,'*',14);f(0,0,'+',6);c(0,'MAX',-.48);c(0,'MIN',.48)
   f(4,4,'+',0);p.fconst(12,0);p.if_(4,'LT',12,lambda:c(4,'+',1))
   M.wrap1(p,4);f(5,5,'+',7);M.wrap1(p,5)
  p.loop_r(9,32,sample);save(0,4);save(2,5);save(3,13)
 read(0,1);p.ifz(0,'EQ',silent,live)
 p.ld(0,C['sbase']);p.seti(2,0)
