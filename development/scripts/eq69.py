"""Passive-style EQ. Coefficients generated offline, 48 kHz, no runtime trig."""
from math import tan, sin, cos, pi
import struct
LF=(20,30,60,100)
HF=(3000,4000,5000,8000,10000,12000,16000)
CUT=(5000,10000,20000)
def pick(x,n):return (x*(n-1)+63)//127
def pole(hz):
 g=tan(pi*hz/48000)
 return g/(1+g)
def peak(hz,w):
 # Unity peak, RBJ band-pass. Store only -a1 and b0, a2 = 1 - 2*b0.
 a=pi*hz/24000
 t=sin(a)/(2*(3.0*(.4/3)**(w/127)))
 return 2*cos(a)/(1+t),t/(1+t)
def gains(x):
 return 10**(9*x/(20*127))-1,10**(-10*x/(20*127))-1
# One 8-byte bandpass pair per width, address rows computed in integers.
data=[]
for hz in HF:
 for w in range(128):data.extend(peak(hz,w))
selector=len(data)
for x in range(128):
 l=LF[pick(x,4)]
 data.extend((pole(l*1.35),pole(l*3.4),pole(CUT[pick(x,3)]),*gains(x)))
# Offset tables in words. Use 1 read per selector plus an index.
bank=struct.pack('<%df'%len(data),*data)
offset=len(bank)
bank+=struct.pack('<256I',*(20*x for x in range(128)),*(1024*pick(x,7) for x in range(128)))
def emit(p,base,param,save,read,index,skip,eq):
 from dnfw.perc import program as P
 f=p.fop
 def val(r,k):
  param(r,k);p.lsh(r,r,-8);p.iconst(12,127);p.iop(r,r,'MIN',12)
 def ptr(r,a):
  p.iconst(12,a);p.iop(r,12,'+',r);p.seti(1,r)
 def row(r,k):
  val(r,k);p.lsh(r,r,2);ptr(r,base+offset);p.ldi(r,0,1);ptr(r,base+4*selector)
 def clear():
  p.iconst(4,0)
  for k in range(12):save(k,4)
 read(5,7)
 p.iconst(12,2);p.if_(5,'NE',12,clear,kind='i')
 index(P.BUFFERS,2);p.seti(4,0);p.ldi(0,0,4)
 p.ifz(0,'EQ',lambda:p.jump('',skip))
 p.seti(4,0);p.seti(5,0)
 # Coefficients per 32 samples. Slew gain changes, initialize from the first frame.
 for i,k in enumerate((68,66,71,73)):
  row(6,k);p.ldi(6,3+i%2,1);read(4,7)
  def slew():
   read(5,i+8);f(6,6,'-',5);p.fconst(12,.25);f(6,6,'*',12);f(6,6,'+',5)
   p.fop(5,6,'*',6);p.fconst(12,1e-10);p.if_(5,'LT',12,lambda:p.iconst(6,0))
  p.ifz(4,'NE',slew)
  save(i+8,6)
 read(4,8)
 for k in range(9,12):
  read(5,k);p.iop(4,4,'OR',5)
 p.ifz(4,'EQ',lambda:(clear(),p.jump('',skip)))
 p.iconst(4,2);save(7,4)
 row(6,67);p.ldi(6,0,1);p.ldi(7,1,1)
 row(8,74);p.ldi(8,2,1)
 val(11,72);p.lsh(11,11,2);ptr(11,base+offset+512);p.ldi(11,0,1)
 val(5,69);p.lsh(5,5,3);p.iop(11,11,'+',5);ptr(11,base)
 p.ldi(11,0,1);p.ldi(10,1,1);f(14,10,'+',10);p.fconst(12,1);f(14,14,'-',12)
 save(6,9)
 for i in range(5):read(i,i)
 # 0..2 passive shelf states, 3..4 direct-form-II transposed resonator.
 # f5 input, f12 sum, f15 temporary. No calls, no coefficient lookup inside loop.
 def sample():
  p.ldpost(5,4)
  p.lsh(12,5,-23);p.iconst(15,255);p.iop(12,12,'AND',15)
  p.if_(12,'EQ',15,lambda:p.iconst(5,0),kind='i')
  p.fpass(12,5)
  for i in range(3):
   f(15,5,'-',i);f(15,15,'*',i+6);f(9,i,'+',15)
   # Read the shelf gain while finishing the TPT integrator update.
   p.e(f'F{i} = F9 + F15, R15 = DM({(8,9,11)[i]}, I3);')
   if i==2:f(9,5,'-',9)
   f(9,9,'*',15);f(12,12,'+',9)
  f(5,5,'*',10);f(15,3,'+',5)
  f(3,15,'*',11);f(3,3,'+',4);f(4,15,'*',14);p.e('F4 = F4 - F5, R5 = DM(10, I3);')
  f(15,15,'*',5);f(12,12,'+',15)
  p.fconst(5,-1);f(12,12,'MAX',5);p.fconst(5,1);f(12,12,'MIN',5)
  p.stpost(5,12)
 p.loop_r(13,32,sample)
 for i in range(5):save(i,i)
 read(9,6)

