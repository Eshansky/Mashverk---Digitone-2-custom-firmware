"""MINI type 11. Three bandlimited oscillators and coloured noise."""
import math
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import mini_layout as ch
def render(p,L,bank):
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
 def eq(k,x,fn,no=None):get(0,k);test(0,"EQ",x,fn,no)
 def exp(r,lo,hi):c(r,'*',math.log2(hi/lo)/127);M.exp2(p,L,r,r);c(r,'*',lo)
 def tri(r):
  c(r,'-',.5);p.iconst(12,0x7fffffff);p.iop(r,r,'AND',12);c(r,'*',-4);c(r,'+',1)
 def random(slot):
  read(0,slot)
  for shift in (13,-17,5):p.lsh(1,0,shift);p.xor(0,0,1,12)
  save(slot,0)
 def timing(r,k):
  get(0,k);p.lsh(0,0,2);p.iconst(12,bank+512);p.iop(0,12,'+',0);p.seti(1,0);p.ldi(r,0,1)
 p.ld(9,C['t']);P.t146(p,10,9)

 for j,slot in enumerate(ch.slots):
  P.half(p,4,M.frame_offset(slot),10);ic(4,'MIN',32512)
  if j in (0,4,8):p.iconst(12,-8);p.float_(4,4,12);c(4,'-',64)
  else:
   p.lsh(4,4,-8)
   if j!=14:
    fl(4);c(4,'*',1/127)
    if j in (1,5,9):c(4,'*',3);c(4,'+',.5);p.trunc(4,4)
    if j in (2,6,10):c(4,'*',.45);c(4,'+',.05)
  put(j,4)
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12)
 def fresh():
  p.iconst(4,0)
  for k in range(13):save(k,4)
  p.iconst(12,0x236741);p.iop(4,12,'+',9);save(4,4)
  p.ld(4,C['lev']);save(5,4);p.iconst(4,7);M.vs(p,'on',4)
 M.v(p,0,'on');test(0,'NE',7,fresh)
 p.ld(0,C['trig']);p.ifz(0,'NE',lambda:(p.iconst(4,1),save(6,4)))
 timing(4,14);c(4,'*',3);c(4,'MIN',1);eq(14,0,lambda:p.fconst(4,1))
 read(5,5);p.ld(6,C['lev']);f(6,6,'-',5);f(6,6,'*',4);f(5,5,'+',6);save(5,5)
 for j in range(3):
  read(4,7+j);c(4,'+',[.00017,.000231,.000289][j]);M.wrap1(p,4);save(7+j,4)
  M.sin_(p,L,4,4);m(4,'*',15);c(4,'*',.16);read(5,5);f(4,4,'+',5);m(4,'+',4*j)
  c(4,'-',69);c(4,'*',1/12);M.exp2(p,L,4,4);c(4,'*',440/48000);c(4,'MIN',.45);put(16+j,4)
  M.recip(p,5,4);put(20+j,5)
 # One contiguous 32-sample pass per oscillator. Dispatch once for the block.
 # R4 phase, R6 increment, R1 inverse increment, R2 level, R3 width.
 def mixptr():
  p.iconst(12,a+128);p.seti(1,12);p.seti(2,12)
 for j in range(3):
  read(4,j);get(6,16+j);get(1,20+j);get(2,4*j+3);get(3,4*j+2)
  p.fconst(12,1);f(10,12,'-',6)
  mixptr()
  def edge(x,sign):
   def left():
    f(11,x,'*',1);c(11,'-',1);f(11,11,'*',11);f(8,8,sign,11)
   def right():
    p.fconst(12,1);f(11,x,'-',12);f(11,11,'*',1);c(11,'+',1);f(11,11,'*',11)
    f(8,8,'-' if sign=='+' else '+',11)
   p.if_(x,'LT',6,left,lambda:p.if_(x,'GT',10,right))
  def oscillator(shape):
   def sample():
    if shape==0:
     p.fpass(8,4);tri(8)
    else:
     if shape==3:
      f(8,3,'+',3);f(5,4,'-',3)
      p.if_(4,'LT',3,lambda:(c(8,'-',2),c(5,'+',1)))
      edge(5,'-')
     else:
      f(8,4,'+',4);c(8,'-',1)
     edge(4,'+')
     if shape==1:
      p.fpass(5,4);tri(5);f(8,8,'+',5);c(8,'*',.67)
    f(8,8,'*',2)
    if j:p.ldpost(7,1);f(8,8,'+',7)
    p.stpost(2,8)
    f(4,4,'+',6);M.wrap1(p,4)
   p.loop_r(9,32,sample)
  eq(4*j+1,2,lambda:oscillator(2),lambda:eq(4*j+1,3,lambda:oscillator(3),lambda:eq(4*j+1,0,lambda:oscillator(0),lambda:oscillator(1))))
  save(j,4)
 mixptr()
 p.ld(0,C['buf']);p.seti(4,0)
 def output(noise):
  if noise:get(2,12);get(3,13);read(5,3);read(0,4)
  def sample():
   p.ldpost(10,1)
   if noise:
    for shift in (13,-17,5):p.lsh(1,0,shift);p.xor(0,0,1,12)
    p.iconst(12,-31);p.float_(4,0,12)
    f(6,4,'-',5);c(6,'*',.08);f(5,5,'+',6)
    p.fconst(12,3);f(7,5,'*',12);f(7,7,'-',4);f(7,7,'*',3);f(4,4,'+',7);f(4,4,'*',2);f(10,10,'+',4)
   c(10,'*',.279);c(10,'MAX',-.95);c(10,'MIN',.95)
   p.stpost(4,10)
  p.loop_r(9,32,sample)
  if noise:save(3,5);save(4,0)
 def silence():
  p.iconst(10,0);p.loop_r(9,32,lambda:p.stpost(4,10))
 read(0,6);p.ifz(0,'EQ',silence,lambda:eq(12,0,lambda:output(False),lambda:output(True)))
