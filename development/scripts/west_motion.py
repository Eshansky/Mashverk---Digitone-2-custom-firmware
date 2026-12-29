"""WEST control-rate functions. State words 4..12 are private to each DSP slot."""
from dnfw.perc import program as P,machines as M
import west_layout as sc
def emit(p,L,a):
 C=L.C; f=p.fop
 def get(r,k):p.ld(r,a+4*k)
 def put(k,r):p.st(a+4*k,r)
 def read(r,k):p.ldi(r,k,3)
 def save(k,r):p.sti(k,3,r)
 def c(r,op,x):p.fconst(12,x);f(r,r,op,12)
 def eq(r,x,yes,no=None):
  p.iconst(12,x);p.if_(r,'EQ',12,yes,no,kind='i')
 def clock(r,k,scale,offset):
  get(r,k);c(r,'*',scale);c(r,'+',offset);M.exp2(p,L,r,r)
 def clamp(r,lo,hi):c(r,'MAX',lo);c(r,'MIN',hi)
 # Shared router. R4 holds a unipolar curve or a bipolar random signal.
 def route(dst,dep):
  get(5,dep);f(4,4,'*',5);get(6,dst)
  for n,(k,scale,lo,hi) in enumerate([(3,6,0,6),(4,1,-1,1),(5,.5,0,.5),(6,1,0,1),(12,5,0,5),(13,1,0,1),(14,6,0,6),(15,1,0,1),(0,12,-64,63),(7,1,0,1),(8,16,.25,32),(8,16,.25,32),(9,64/1200,-64/1200,63/1200),(2,2,-4,3.9375)],1):
   def apply():
    get(7,k);c(4,'*',scale);f(7,7,'+',4);clamp(7,lo,hi)
    if n==12:
     # A zero-depth route must not quantize the other source's continuous ratio.
     def quantize():
      c(7,'*',4);c(7,'+',.5);p.trunc(7,7);p.iconst(12,0);p.float_(7,7,12);c(7,'*',.25)
     p.ifz(4,'NE',quantize,kind='f')
    put(k,7)
   eq(6,n,apply)
 # R11 is the cycle pulse. Mode 1 one-shot, 2 gate, 3 cycling.
 p.ld(11,C['trig'])
 def curve():
  get(8,19);read(4,4);read(5,5);read(7,6)
  def strike():
   get(0,21);p.ifz(0,'NE',lambda:p.fconst(4,0))
   p.iconst(5,1);p.fconst(7,0)
  p.ifz(11,'NE',strike)
  def release():
   p.ld(1,C['t']);p.iconst(0,1);P._shift_by(p,0,1)
   p.ld(1,P.TRIG_WORD+4);p.iop(0,0,'AND',1)
   p.ifz(0,'NE',lambda:p.iconst(5,3))
  eq(8,2,release)
  def rise():
   clock(6,16,-13,-1);f(4,4,'+',6)
   def peak():p.fconst(4,1);p.iconst(5,2);p.fconst(7,0)
   p.fconst(12,1);p.if_(4,'GE',12,peak)
  def hold():
   def timed():
    clock(6,20,-13,0);f(7,7,'+',6)
    p.fconst(12,1);p.if_(7,'GE',12,lambda:p.iconst(5,3))
   eq(8,2,lambda:None,timed)
  def fall():
   clock(6,17,-13,-1);f(4,4,'-',6)
   def done():
    p.fconst(4,0);p.iconst(5,0)
    def repeat():p.iconst(5,1);p.iconst(11,1)
    eq(8,3,repeat)
   p.fconst(12,0);p.if_(4,'LE',12,done)
  eq(5,1,rise,lambda:eq(5,2,hold,lambda:eq(5,3,fall,lambda:eq(8,3,strike))))
  save(4,4);save(5,5);save(6,7)
  p.fconst(12,1);f(5,12,'-',4);f(5,5,'*',4);get(6,18);f(5,5,'*',6);f(4,4,'-',5)
  route(22,23)
 def off():
  p.iconst(4,0);save(4,4);save(5,4)
 get(0,19);p.ifz(0,'NE',curve,off)
 def random():
  get(8,27);read(4,7);read(5,8);read(6,9)
  p.ld(9,C['trig'])
  def internal():
   clock(7,24,10,-15)
   f(4,4,'+',7)
   def tick():c(4,'-',1);p.iconst(9,1)
   p.fconst(12,1);p.if_(4,'GE',12,tick)
  def timed():
   get(0,29);p.ifz(0,'NE',lambda:p.ipass(9,11),internal)
  eq(8,1,lambda:None,timed)
  def nextval():
   read(0,10)
   for n in (13,-17,5):
    p.lsh(1,0,n);p.xor(0,0,1,12)
   save(10,0);p.iconst(12,-31);p.float_(7,0,12)
   get(10,28);f(7,7,'*',10)
   def walk():f(7,7,'+',5)
   eq(8,4,walk);clamp(7,-1,1);p.fpass(5,7)
  p.ifz(9,'NE',nextval)
  save(7,4);save(8,5)
  clock(7,25,-10,0)
  eq(8,3,lambda:c(7,'*',.035))
  f(4,5,'-',6);f(4,4,'*',7);f(4,4,'+',6);save(9,4)
  get(5,26);f(4,4,'+',5);clamp(4,-1,1);route(30,31)
 get(0,27);p.ifz(0,'NE',random)
