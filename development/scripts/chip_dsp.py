"""CHIP type 8. Control rate 1500 Hz. Scratch 0..127, persistent 56 words per voice."""
import math
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import chip_layout as ch
def chip(p,L,bank,trim=1.0):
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
 def eq(k,x,fn):get(0,k);test(0,'EQ',x,fn)
 def exp(r,lo,hi):c(r,'*',math.log2(hi/lo)/127);M.exp2(p,L,r,r);c(r,'*',lo)
 def mod(r,n,top):
  for i in reversed(range((top//n).bit_length())):
   d=n<<i;test(r,'GE',d,lambda:ic(r,'+',-d))
 def lookup(r,k,i):
  p.lsh(1,i,2);p.iconst(12,a+4*k);p.iop(1,12,'+',1);p.seti(1,1);p.ldi(r,0,1)
 p.ld(9,C['t']);P.t146(p,10,9)
 import frame48
 frame48.prepare(p)
 for j,slot in enumerate(ch.slots):
  frame48.fetch(p,slot);p.lsh(4,4,-8);ic(4,'MIN',ch.span[j])
  if j!=12 and j!=19:
   fl(4)
   if ch.top[j]!=127:c(4,'*',ch.top[j]/ch.span[j]);c(4,'+',.5);p.trunc(4,4)
  put(j,4)
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12)
 def fresh():
  p.iconst(4,0)
  for k in range(18):save(k,4)
  p.iconst(4,1);save(4,4);p.fconst(4,1);save(5,4);p.fconst(4,.25);save(1,4)
  p.iconst(4,4);M.vs(p,'on',4)
 M.v(p,0,'on');test(0,'NE',4,fresh)
 p.ld(0,C['trig']);p.ifz(0,'NE',lambda:(fresh(),p.iconst(4,1),save(12,4)))
 # One phase, one counter (24 is a multiple of all cycles including divided ping).
 read(6,6);read(7,7)
 def tick():
  c(6,'-',1);ic(7,'+',1)
  test(7,'GE',24,lambda:(p.iconst(7,0),p.iconst(4,1),save(8,4)))
 p.fconst(12,1);p.if_(6,'GE',12,tick);save(7,7)
 get(4,20);exp(4,3/1500,96/1500);f(4,4,'+',6);save(6,4)
 # ARP. n is LEN-1. DOWN keeps root first.
 p.iconst(5,0)
 def random(r):
  p.iconst(12,0);p.iop(4,r,"OR",12);fl(4);c(4,'*',.61803399);c(4,'+',.31);M.frac(p,4);c(4,'*',4);p.trunc(r,4)
 def arp(n):
  read(5,7)
  def ping():
   mod(5,2*n,23);test(5,'GT',n,lambda:(p.iconst(12,2*n),p.iop(5,12,'-',5)))
  def ordinary():
   mod(5,n+1,23)
   eq(21,1,lambda:p.ifz(5,'NE',lambda:(p.iconst(12,n+1),p.iop(5,12,'-',5))))
   def rnd():
    read(5,7);p.ifz(5,'NE',lambda:random(5));mod(5,n+1,3)
   eq(21,3,rnd)
  get(0,21);test(0,'EQ',2,ping,ordinary)
 for n in range(1,4):eq(19,n,lambda:arp(n))
 put(52,5);p.fconst(4,64);put(15+40,4)
 for j in range(3):get(4,16+j);put(56+j,4)
 lookup(8,55,5);c(8,'-',64);put(32,8)
 # MACRO phase is derived from the exact ARP tick and remainder.
 read(5,7);fl(5);f(5,5,'+',6)
 for i in range(5):eq(29,i,lambda:c(5,'*',2**(i-2)))
 p.trunc(5,5)
 def once():
  ic(5,'MIN',3);read(0,8);p.ifz(0,'NE',lambda:p.iconst(5,3))
 def ping():
  mod(5,6,95);test(5,'GT',3,lambda:(p.iconst(12,6),p.iop(5,12,'-',5)))
 eq(30,1,once);eq(30,2,ping);eq(30,3,lambda:p.ifz(5,'NE',lambda:random(5)))
 ic(5,'AND',3);put(53,5);lookup(4,24,5);put(33,4)
 get(4,31);c(4,'*',1/127);put(34,4)
 def target(j):
  get(4,33);m(4,'-',j);m(4,'*',34);m(4,'+',j);put(j,4)
 for dest,j in [(1,1),(2,5),(4,15)]:eq(28,dest,lambda:target(j))
 def pitch():
  get(4,33);c(4,'-',64);m(4,'*',34);m(4,'+',32);put(32,4)
 eq(28,3,pitch)
 # LFOs advance by phase increments so rate changes preserve phase.
 for j,k,lo,hi in [(11,9,.15,18),(23,10,2,18)]:
  get(4,j);exp(4,lo/1500,hi/1500);read(5,k);f(4,4,'+',5);M.wrap1(p,4);save(k,4)
  M.sin_(p,L,4,4);put(35+k-9,4)
 get(8,36);m(8,'*',22);c(8,'*',.0065);m(8,'+',32);p.ld(4,C['lev']);f(8,8,'+',4);c(8,'-',133)
 for i,j in enumerate([0,4,9]):
  p.fpass(4,8);m(4,'+',j);c(4,'*',1/12);M.exp2(p,L,4,4);c(4,'*',440/48000);c(4,'MIN',.48);put(37+i,4)
  if i<2:
   M.recip(p,5,4);put(60+i,5)
   get(4,j+1);c(4,'*',.4375/127);c(4,'+',.0625)
   get(5,j+2);m(5,'*',35);c(5,'*',(.34 if not i else -.34)/127);f(4,4,'+',5)
   c(4,'MAX',.035);c(4,'MIN',.965);put(40+i,4)
   c(4,'*',-2);put(62+i,4)
 for i,j in enumerate([3,7,10,15]):
  get(4,j);c(4,'*',.245/127);put(42+i,4)
 get(4,13);exp(4,160/48000,18000/48000);put(46,4)
 get(4,14);exp(4,4.60517/(.012*48000),4.60517/(2*48000));p.fconst(12,1);f(4,12,'-',4)
 get(5,14);p.fconst(12,127);p.if_(5,'GE',12,lambda:p.fconst(4,1));put(47,4)
 get(4,8);p.lsh(4,4,7);ic(4,'+',bank);put(48,4)
 get(4,33);c(4,'*',7/127);c(4,'+',.5);p.trunc(4,4);p.lsh(4,4,7);ic(4,'+',bank);put(49,4)
 p.fconst(4,0);eq(28,0,lambda:get(4,34));put(50,4)
 p.iconst(4,6);eq(12,1,lambda:p.iconst(4,14));put(51,4)
 # Keep only a bounded index in persistent state. Crossfade the two 4-bit waves for 32 samples.
 read(4,13);ic(4,'AND',7);get(5,49);ic(5,'+',-bank);p.lsh(5,5,-7);save(13,5)
 read(0,14);p.ifz(0,'EQ',lambda:(read(4,13),p.iconst(0,1),save(14,0)))
 p.lsh(4,4,7);ic(4,'+',bank);put(64,4)
 # Block-local crossfade, noise gain and gate.
 p.fconst(13,0);get(14,45);read(15,12)
 p.ld(0,C['buf']);p.seti(4,0)
 def sample():
  p.fconst(10,0)
  for i in range(2):
   read(4,i);get(5,40+i);get(6,37+i);get(8,62+i)
   p.if_(4,'LT',5,lambda:c(8,'+',2))
   # Signed distance to the nearest pulse edge, with polyBLEP correction.
   def edge(op):
    p.fpass(7,5);p.fconst(12,.5);p.if_(7,'GT',12,lambda:c(7,'-',1))
    p.iconst(12,0x7fffffff);p.iop(11,7,'AND',12)
    def correct():
     m(11,'*',60+i);c(11,'-',1);f(11,11,'*',11)
     p.fconst(12,0);p.if_(7,'GE',12,lambda:c(11,'*',-1))
     f(8,8,op,11)
    p.if_(11,'LT',6,correct)
   f(5,4,'-',5);p.fconst(12,0);p.if_(5,'LT',12,lambda:c(5,'+',1));edge('-')
   p.fpass(5,4);edge('+')
   f(4,4,'+',6);M.wrap1(p,4);save(i,4);m(8,'*',42+i);f(10,10,'+',8)
  read(4,2);p.fpass(5,4);c(5,'*',32);p.trunc(5,5);ic(5,'MIN',31);p.lsh(5,5,2)
  for j in (0,1):
   get(12,48+j);p.iop(0,12,'+',5);p.seti(1,0);p.ldi(6+j,0,1)
  get(12,64);p.iop(0,12,'+',5);p.seti(1,0);p.ldi(8,0,1)
  c(13,'+',1/32)
  f(7,7,'-',8);f(7,7,'*',13);f(7,7,'+',8)
  f(7,7,'-',6);m(7,'*',50);f(6,6,'+',7);m(6,'*',44);f(10,10,'+',6)
  m(4,'+',39);M.wrap1(p,4);save(2,4)
  read(4,3);m(4,'+',46);read(5,4)
  def clock():
   c(4,'-',1);p.lsh(6,5,-1);p.xor(7,5,6,12);ic(7,'AND',1)
   def shift(n):
    p.lsh(7,7,n);ic(6,'AND',(1<<n)-1);p.iop(5,6,'OR',7)
   get(0,51);test(0,'EQ',6,lambda:shift(6),lambda:shift(14))
   p.ifz(5,'EQ',lambda:p.iconst(5,1));save(4,5)
  p.fconst(12,1);p.if_(4,'GE',12,clock);save(3,4)
  ic(5,'AND',1);fl(5);c(5,'*',2);c(5,'-',1);read(6,5);f(5,5,'*',6);f(5,5,'*',14)
  m(6,'*',47);save(5,6);f(10,10,'+',5)
  read(5,11);f(10,10,'-',5);p.fpass(6,10);c(6,'*',.003);f(5,5,'+',6);save(11,5)
  c(10,'*',.71*trim);p.ifz(15,"EQ",lambda:p.fconst(10,0));p.stpost(4,10)
 p.loop_r(9,32,sample)
