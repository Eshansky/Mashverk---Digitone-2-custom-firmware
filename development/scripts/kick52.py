"""Independent drum voices."""
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import west_layout as sc,drum_layout as dr
def render(p,L):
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
 from kick52_layout import BASE
 import frame48, retrigger91
 p.ld(9,C['t']);P.t146(p,10,9);retrigger91.prepare(p,L,12)
 def table(k,row):
  p.lsh(0,5,2);p.iconst(12,BASE+512*row);p.iop(0,12,'+',0);p.seti(1,0);p.ldi(4,0,1);put(k,4)
 for j,slot in enumerate(dr.slots[:16]):
  frame48.fetch(p,slot);ic(4,'MIN',32512)
  p.iconst(12,-8);p.float_(4,4,12)
  if j in (3,4,9,10,13,15):
   c(4,'+',.5);p.trunc(5,4);put(j,5)
   continue
  if not j:c(4,'-',64)
  elif j==8:c(4,'*',3/127);c(4,'+',.5);p.trunc(4,4)
  elif j in (6,14):
   c(4,'-',64);p.iconst(12,0)
   p.if_(4,'GT',12,lambda:c(4,'*',1/63),lambda:c(4,'*',1/64))
   if j==14:c(4,'*',2)
  else:c(4,'*',{2:6,5:1440,7:.49,11:.34,12:1.45}.get(j,1)/127)
  put(j,4)
 retrigger91.commit(p,L,dr.slots[:16])
 # Table lookup uses I1 after all interleaved controls are fetched.
 for j in (3,4,9,10,13,15):
   get(5,j)
   if j==3:table(16,0)
   table(j,{3:1,4:1,9:4,10:2,13:2,15:3}[j])
   if j==4:test(5,'EQ',127,lambda:(p.iconst(4,0),put(4,4)))
   if j!=9:test(5,'EQ',0,lambda:(p.fconst(4,2),put(j,4)))
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12)
 def reset():
  p.iconst(4,0)
  for k in range(4):save(k,4)
  p.iconst(4,12);M.vs(p,'on',4)
 M.v(p,0,'on');test(0,'NE',12,reset)
 def trigger():
  reset();p.iconst(4,1);save(3,4)
 p.ld(0,C['trig']);p.ifz(0,'NE',trigger)
 p.ld(0,C['buf']);p.seti(4,0)
 def silent():
  p.iconst(4,0);p.loop_r(9,32,lambda:p.stpost(4,4))
 def live():
  p.ld(4,C['lev']);m(4,'+',0);c(4,'-',60);c(4,'*',1/12);M.exp2(p,L,4,4)
  c(4,'*',50/48000);put(17,4)
  get(4,2);m(4,'-',14);put(18,4)
  get(4,6);p.iconst(12,0);f(5,4,'MAX',12);put(19,5);f(4,4,'MIN',12);put(20,4)
  read(8,0);read(10,1);read(11,2)
  def decay(r,k):
   get(12,k);f(r,8,'*',12);p.fconst(12,1);f(r,12,'-',r);c(r,'MAX',0)
   get(0,k);p.fconst(12,2);p.if_(0,'EQ',12,lambda:p.iconst(r,0))
  def sample():
   # R8 age, R10 body phase, R11 exciter phase. Pitch in octaves.
   get(12,5);f(4,8,'-',12);get(12,16);f(5,4,'-',12)
   def first():
    c(4,'MAX',0);m(4,'*',3);c(4,'MIN',1)
    p.fconst(12,1);f(5,12,'-',4)
    for r,k in [(4,19),(5,20)]:
     f(6,r,'*',r);f(6,6,'*',6);f(6,r,'-',6);m(6,'*',k)
     if r==4:p.iconst(12,0);f(7,6,"+",12)
     else:f(5,5,'+',6);f(5,5,'+',7)
    m(5,'*',18);m(5,'+',14)
   def second():
    m(5,'*',15);p.fconst(12,1);f(5,12,'-',5);c(5,'MAX',0);m(5,'*',14)
    get(0,15);p.fconst(12,2);p.if_(0,'EQ',12,lambda:p.iconst(5,0))
   p.iconst(12,0);p.if_(5,'LT',12,first,second)
   M.exp2(p,L,5,5);m(5,'*',17);c(5,'MIN',.42);f(10,10,'+',5);M.wrap1(p,10)
   p.iconst(12,0);f(4,10,"+",12);M.interp(p,6,4,sc.BANK,127.999,128)
   decay(7,4);m(7,'*',1)
   def morph():
    # 15th harmonic vanishes before Nyquist.
    c(5,'*',-64);c(5,'+',2);c(5,'MIN',1);c(5,'MAX',0);f(7,7,'*',5)
    p.iconst(12,0);f(4,10,"+",12);M.interp(p,5,4,sc.BANK+3*516,127.999,128)
    f(5,5,'-',6);f(5,5,'*',7);f(6,6,'+',5)
   p.iconst(12,0);p.if_(7,'GT',12,morph)
   decay(7,13);f(7,7,'*',7);m(7,'*',12);c(7,'+',1);m(7,'*',7);f(6,6,'*',7)
   decay(7,10);f(7,7,'*',7);m(7,'*',11)
   def click():
    m(11,'+',9);M.wrap1(p,11)
    p.iconst(12,0);f(4,11,"+",12);M.interp(p,5,4,sc.BANK,127.999,128)
    get(0,8)
    def impact():
     get(4,9);f(4,4,'*',8);c(4,'*',-2);c(4,'+',1);c(4,'MAX',0);f(5,4,'*',4)
    def colored():
     get(4,9);c(4,'*',-16);c(4,'+',2.5);c(4,'MAX',0);c(4,'MIN',1)
     f(13,5,'*',5);c(13,'*',-4);c(13,'+',3);f(13,13,'*',5)
     get(0,8);test(0,'EQ',2,lambda:c(13,'*',.38),lambda:c(13,'*',-.83))
     f(13,13,'*',4);f(5,5,'+',13);c(5,'*',.72)
    test(0,'EQ',0,impact,lambda:test(0,'GT',1,colored))
    f(5,5,'*',7);f(6,6,'+',5)
   p.iconst(12,0);p.if_(7,'GT',12,click)
   c(6,'MAX',-.94);c(6,'MIN',.94);p.stpost(4,6);c(8,'+',1)
  p.loop_r(9,32,sample)
  save(0,8);save(1,10);save(2,11)
 read(0,3);p.ifz(0,'NE',live,silent)
 p.ld(0,C['sbase']);p.seti(2,0)
