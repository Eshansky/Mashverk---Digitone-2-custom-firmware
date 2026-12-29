"""Independent low-pass gate with optical decay."""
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
  f(4,4,'-',8)
  value(5,66,1);M.interp(p,7,5,bank+1024,126.999,1.)
  p.fpass(5,8);c(5,'*',1.6);c(5,'+',.75);f(5,5,'*',7);c(5,'MIN',.95)
  p.fconst(12,0);p.if_(4,'GT',12,lambda:p.fconst(5,.55))
  f(11,4,'*',5);f(4,8,'+',11);save(2,4);c(11,'*',1/32)
  c(4,'*',127);save(8,4);M.interp(p,6,4,bank,126.999,1.)
  # TPT state variable LP. Q=0.5+4*r^2. The table stores G=g/(1+g).
  # h=(1-G)^2/(1+(1/Q-2)*G*(1-G)), gh=g*h.
  value(7,68,1/127);f(7,7,'*',7)
  p.fpass(4,7);c(4,'*',4);c(4,'+',.5);M.recip(p,10,4)
  p.fconst(12,1);f(4,12,'-',6)
  M.recip(p,2,4);f(2,2,'*',6)
  f(3,4,'*',4);f(6,6,'*',4)
  c(10,'-',2);f(10,10,'*',6);c(10,'+',1);M.recip(p,5,10)
  f(3,3,'*',5);f(6,6,'*',5)
  f(14,7,'*',7);c(14,'*',-.29289322);c(14,'+',1)
  read(0,0);read(1,1)
  p.iconst(7,255);p.fconst(10,-.98);p.fconst(15,.98)
  def sample():
   p.e('F8 = F8 + F11, R4 = DM(I4, M6);')
   p.lsh(5,4,-23);p.iop(5,5,'AND',7)
   p.if_(5,'EQ',7,lambda:p.iconst(4,0),kind='i')
   f(4,4,'-',1);f(4,4,'*',6);f(5,0,'*',3);f(4,4,'+',5)
   f(5,4,'-',0);f(0,4,'+',5)
   f(5,2,'*',4);f(4,1,'+',5);f(1,4,'+',5)
   f(4,4,'*',8);f(4,4,'*',14)
   f(4,4,'MAX',10);f(4,4,'MIN',15);p.stpost(5,4)
  p.loop_r(13,32,sample);save(0,0);save(1,1)
  p.lsh(0,1,-23);p.iconst(12,255);p.iop(0,0,'AND',12);eq(0,255,clear)
 p.iconst(9,0)
 top=p.label('track');skip=p.label('next');p.place(top)
 index(STATE,7);p.seti(3,0)
 p.lsh(11,9,1);P.half(p,4,180,11)
 def bypass():p.iconst(4,0);save(7,4);p.jump('',skip)
 import peq70
 def equalizer():
  P.t146(p,10,9)
  peq70.emit(p,bank-len(peq70.bank),param,save,read,index,skip,eq)
  p.jump('',skip)
 eq(4,7,equalizer)
 p.iconst(12,6);p.if_(4,'NE',12,bypass,kind='i')
 P.t146(p,10,9);read(5,7)
 def enter():
  clear();p.iconst(4,1);save(7,4)
 p.iconst(12,1);p.if_(5,'NE',12,enter,kind='i')
 gate()
 p.place(skip);p.iconst(12,1);p.iop(9,12,'+',9)
 p.iconst(12,16);p.e('COMP(R9, R12);');p.jump('LT',top)
 from live77_dsp import FILTER
 p.e(f'JUMP {FILTER:#x};');p.emit_subs()
 p.raw('.wr_filter..end:');p.raw('      .type wr_filter.,STT_FUNC;')
 return p.text()

import struct
def decay_ms(x):
 for a,b,y,z in [(0,32,5,35),(32,64,35,120),(64,96,120,450),(96,127,450,2000)]:
  if x<=b:return y*(z/y)**((x-a)/(b-a))
def damp(x):
 # Calibrate time to 1% opening from fully open for the nonlinear recurrence.
 lo,hi=0.,.6
 for _ in range(24):
  k=(lo+hi)*.5;g=1.
  for i in range(round(1.5*decay_ms(x))):g*=1-min(.95,k*(.75+1.6*g))
  if g>.01:lo=k
  else:hi=k
 return hi
def hz(x):return 20*900**(x/127)
def coeff(x):
 g=math.tan(math.pi*hz(x)/48000)
 return g/(1+g)
def time(x):return .0015+.00014*x*x+.000000021*x**4
bank=struct.pack('<256f',*(coeff(i) for i in range(128)),*(1/(1500*time(i)) for i in range(128)))
bank+=struct.pack('<128f',*map(damp,range(128)))
