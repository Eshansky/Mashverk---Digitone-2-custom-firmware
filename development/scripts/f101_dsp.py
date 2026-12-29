"""101 FLTR, after synth mixing, before telemetry and stock base/width."""
import math
from dnfw.perc import program as P, machines as M
from dnfw.waverider import dsp as D
SW=D.SMP_SW+0x1a00
STATE=D.SMP_STATE_DM
def program(bank):
 p=P.Prog('emit',prefix='flt',fast=True)
 p.raw('.SECTION/PM seg_pmco;')
 p.raw('.GLOBAL wr_filter.;')
 p.raw('wr_filter.:')
 f=p.fop
 def c(r,op,v):p.fconst(12,v);f(r,r,op,12)
 def read(r,k):p.ldi(r,k,3)
 def save(k,r):p.sti(k,3,r)
 def eq(r,x,body,other=None):
  p.iconst(12,x);p.if_(r,'EQ',12,body,other,kind='i')
 def index(addr,shift):
  p.lsh(0,9,shift);p.iconst(12,addr);p.iop(0,12,'+',0)
 def param(r,k):P.half(p,r,M.frame_offset(k),10)
 def value(r,k,scale):
  param(r,k);p.iconst(12,-8);p.float_(r,r,12);c(r,'MIN',127);c(r,'*',scale)
 def speed(r,k):
  param(r,k);p.lsh(0,r,-8);p.iconst(12,127);p.iop(0,0,'MIN',12)
  p.lsh(0,0,2);p.iconst(12,bank+512);p.iop(0,12,'+',0);p.seti(1,0);p.ldi(r,0,1)
 def clear():
  p.iconst(4,0)
  for k in range(8):save(k,4)
 def env():
  # State 4 level, 5 stage, 6 delay phase. Reset flag applies to retriggers.
  read(4,4);read(5,5)
  p.iconst(1,1);P._shift_by(p,1,9);p.ld(0,P.TRIG_WORD+4);p.iop(0,0,'AND',1)
  p.ifz(0,'NE',lambda:p.iconst(5,4))
  p.ld(0,P.TRIG_WORD);p.lsh(0,0,-16);p.iop(0,0,'AND',1)
  def strike():
   param(6,75);p.ifz(6,'NE',lambda:p.fconst(4,0))
   p.iconst(5,1);p.iconst(6,0);save(6,6)
  p.ifz(0,'NE',strike)
  def delay():
   speed(6,70);read(7,6);f(7,7,'+',6);save(6,7)
   param(6,70);p.ifz(6,'EQ',lambda:p.fconst(7,1))
   p.fconst(12,1);p.if_(7,'GE',12,lambda:p.iconst(5,2))
  def attack():
   speed(6,71);f(4,4,'+',6);c(4,'MIN',1)
   p.fconst(12,1);p.if_(4,'GE',12,lambda:p.iconst(5,3))
  def decay():
   speed(6,72);c(6,'*',5);c(6,'MIN',1)
   value(7,73,1/127);f(7,7,'-',4);f(7,7,'*',6);f(4,4,'+',7)
  def release():
   speed(6,74);f(4,4,'-',6);c(4,'MAX',0)
   p.ifz(4,'EQ',lambda:p.iconst(5,0))
  eq(5,1,delay);eq(5,2,attack,lambda:(eq(5,3,decay),eq(5,4,release)))
  save(4,4);save(5,5)
 def voice():
  # Buffer pointer for this voice, shared with the stock mix.
  index(P.BUFFERS,2);p.seti(1,0);p.ldi(0,0,1)
  p.ifz(0,'EQ',lambda:p.jump('',skip))
  p.seti(4,0);p.seti(5,0)
  env()
  value(5,69,1);c(5,'-',64);c(5,'*',1.25);f(4,4,'*',5)
  value(5,67,1);f(4,4,'+',5)
  value(6,79,.01);c(6,'MIN',1)
  p.lsh(11,9,1);P.half(p,5,2,11);p.iconst(12,-8);p.float_(5,5,12);c(5,'MIN',127)
  c(5,'-',60);c(5,'*',127*math.log(2)/(12*math.log(900)));f(5,5,'*',6);f(4,4,'+',5)
  save(8,4)
  M.interp(p,6,4,bank,126.999,1.)
  # HP uses the mirrored TPT poles (z -> -z), including the feedback solve.
  p.fconst(11,1);read(0,7)
  eq(0,2,lambda:(p.fconst(11,-1),p.fconst(12,1),f(6,12,'-',6)))
  value(7,68,1/127);f(7,7,'*',7);c(7,'*',3.98)
  p.fpass(10,7);c(10,'*',.28);c(10,'+',1)
  f(4,6,'*',6);f(4,4,'*',4);f(4,4,'*',7);c(4,'+',1);M.recip(p,8,4)
  p.fconst(12,1);f(4,12,'-',6);f(7,7,'*',4)
  for k in range(4):read(k,k)
  def sample():
   p.ldpost(4,4)
   # A nonfinite source sample must not poison the feedback path.
   p.lsh(5,4,-23);p.iconst(12,255);p.iop(5,5,'AND',12)
   p.if_(5,'EQ',12,lambda:p.iconst(4,0),kind='i')
   f(5,0,'*',6);f(5,5,'+',1);f(5,5,'*',6);f(5,5,'+',2);f(5,5,'*',6);f(5,5,'+',3)
   f(5,5,'*',7);f(4,4,'-',5);f(4,4,'*',8);c(4,'MAX',-1.5);c(4,'MIN',1.5)
   for k in range(4):
    f(5,4,'-',k);f(5,5,'*',6);f(4,k,'+',5);f(k,4,'+',5);f(k,k,'*',11)
   f(4,4,'*',10);c(4,'MAX',-.98);c(4,'MIN',.98);p.stpost(5,4)
  p.loop_r(13,32,sample)
  for k in range(4):save(k,k)
  p.lsh(0,3,-23);p.iconst(12,255);p.iop(0,0,'AND',12);eq(0,255,clear)
 def gate():
  # Buffer pointer for this voice, shared with the stock mix.
  index(P.BUFFERS,2);p.seti(1,0);p.ldi(0,0,1)
  p.ifz(0,'EQ',lambda:p.jump('',skip))
  p.seti(4,0);p.seti(5,0)
  env()
  value(5,69,1);c(5,'-',64);c(5,'*',1.25);f(4,4,'*',5)
  value(5,67,1);f(4,4,'+',5)
  value(6,79,.01);c(6,'MIN',1)
  p.lsh(11,9,1);P.half(p,5,2,11);p.iconst(12,-8);p.float_(5,5,12);c(5,'MIN',127)
  c(5,'-',60);c(5,'*',127*math.log(2)/(12*math.log(900)));f(5,5,'*',6);f(4,4,'+',5)
  # One optocoupler per voice. Fast opening, long dark tail.
  c(4,'MAX',0);c(4,'MIN',127);c(4,'*',1/127);read(8,2)
  f(4,4,'-',8);p.fpass(5,8);c(5,'*',.09);c(5,'+',.016)
  p.fconst(12,0);p.if_(4,'GT',12,lambda:p.fconst(5,.55))
  f(11,4,'*',5);f(4,8,'+',11);save(2,4);c(11,'*',1/32)
  c(4,'*',127);save(8,4);M.interp(p,6,4,bank,126.999,1.)
  value(7,68,1/127);f(7,7,'*',7);c(7,'*',2.4)
  # Two trapezoidal poles, solve the feedback loop before integration.
  f(4,6,'*',6);f(4,4,'*',7);c(4,'+',1);M.recip(p,10,4)
  p.fpass(14,7);c(14,'+',1)
  p.fconst(12,1);f(4,12,'-',6);f(7,7,'*',4)
  read(0,0);read(1,1)
  def sample():
   p.ldpost(4,4)
   p.lsh(5,4,-23);p.iconst(12,255);p.iop(5,5,'AND',12)
   p.if_(5,'EQ',12,lambda:p.iconst(4,0),kind='i')
   f(5,0,'*',6);f(5,5,'+',1);f(5,5,'*',7);f(4,4,'-',5);f(4,4,'*',10)
   c(4,'MAX',-1.5);c(4,'MIN',1.5)
   for k in range(2):
    f(5,4,'-',k);f(5,5,'*',6);f(4,k,'+',5);f(k,4,'+',5)
   f(8,8,'+',11);f(4,4,'*',8);f(4,4,'*',14)
   c(4,'MAX',-.98);c(4,'MIN',.98);p.stpost(5,4)
  p.loop_r(13,32,sample);save(0,0);save(1,1)
  p.lsh(0,1,-23);p.iconst(12,255);p.iop(0,0,'AND',12);eq(0,255,clear)
 p.iconst(9,0)
 top=p.label('track');skip=p.label('next');p.place(top)
 index(STATE,7);p.seti(3,0)
 p.lsh(11,9,1);P.half(p,4,180,11)
 def bypass():p.iconst(4,0);save(7,4);p.jump('',skip)
 def legacy101():
  p.iconst(12,6);p.if_(4,'NE',12,bypass,kind='i')
  param(4,66);p.lsh(4,4,-8)
  p.iconst(12,2);p.if_(4,'GE',12,bypass,kind='i')
  p.iconst(12,1);p.iop(4,12,'+',4)
 p.iconst(12,6);p.if_(4,'LT',12,bypass,kind='i')
 P.t146(p,10,9);eq(4,7,lambda:p.iconst(4,3),legacy101)
 read(5,7)
 def enter():
  p.iconst(0,0)
  for k in range(4):save(k,0)
  p.ifz(5,'EQ',lambda:(save(4,0),save(5,0),save(6,0)))
  save(7,4)
 p.if_(4,'NE',5,enter,kind='i')
 read(0,7);eq(0,3,gate,voice)
 p.place(skip);p.iconst(12,1);p.iop(9,12,'+',9)
 p.iconst(12,16);p.e('COMP(R9, R12);');p.jump('LT',top)
 p.e(f'JUMP {D.SMP_SW:#x};');p.emit_subs()
 p.raw('.wr_filter..end:');p.raw('      .type wr_filter.,STT_FUNC;')
 return p.text()
