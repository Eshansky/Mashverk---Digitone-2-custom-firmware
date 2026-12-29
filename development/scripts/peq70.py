"""Tone shaping on the SHARC. One TPT low shelf and two TPT bell sections."""
from math import tan,pi,log2
import struct
slots=(69,72,74,68,66,71,67,73)
defaults=(64,64,64,52,30,72,105,52)
def db(v):return (v-64)*12/(64 if v<64 else 63)
def freq(v):return 20*1000**(v/127)
def q(v):return .25*32**(v/127)
def warp(v):return tan(pi*freq(v)/48000)
def row(v):
 a=10**(db(v)/40)
 return a*a-1,1/a,warp(v),1/q(v)
bank=b''.join(struct.pack('<ffff',*row(v)) for v in range(128))
def emit(p,base,param,save,read,index,skip,eq):
 from dnfw.perc import program as P,machines as M
 f=p.fop
 def lookup(slot):
  param(6,slot);p.lsh(6,6,-8);p.iconst(12,127);p.iop(6,6,'MIN',12)
  p.lsh(6,6,4);p.iconst(12,base);p.iop(6,12,'+',6);p.seti(1,6)
 def slew(r,k,zero=False):
  def ramp():
   read(4,k);f(r,r,'-',4);p.fconst(12,.25);f(r,r,'*',12);f(r,r,'+',4)
   if zero:
    f(4,r,'*',r);p.fconst(12,1.e-10);p.if_(4,'LT',12,lambda:p.iconst(r,0))
  p.ifz(11,'NE',ramp)
  save(k,r)
 def reset():
  p.iconst(4,0)
  for k in (0,1,2,3,4,7):save(k,4)
 # I3 is the existing 32-word filter state of this voice.
 index(P.BUFFERS,2);p.seti(4,0);p.ldi(0,0,4)
 p.ifz(0,'EQ',lambda:p.jump('',skip))
 p.seti(4,0);p.seti(5,0)
 read(11,7)
 p.iconst(12,2);p.if_(11,'NE',12,lambda:(reset(),p.iconst(11,0)),kind='i')
 for j in range(3):
  lookup(slots[j]);p.ldi(5,0,1);p.ldi(6,1,1)
  slew(5,8+j,True);slew(6,11+j)
 read(4,8)
 for k in [9,10]:
  read(5,k);p.iop(4,4,'OR',5)
 p.ifz(4,'EQ',lambda:(reset(),p.jump('',skip)))
 p.iconst(4,2);save(7,4)
 # Smooth physical parameters before evaluating the stable integrator
 # coefficients. All 32 samples then run with the same coefficients.
 for j in range(3):
  lookup(slots[j+4]);p.ldi(5,2,1);slew(5,14+j)
  read(2,11+j)
  if not j:
   f(2,2,'*',5);p.fconst(12,1);f(5,2,'+',12);M.recip(p,3,5);f(3,3,'*',2);save(19,3)
  else:
   lookup(slots[7 if j==1 else 3]);p.ldi(6,3,1);slew(6,16+j)
   f(2,2,'*',6) # k = 1/(Q*A)
   f(3,5,'+',2);f(3,3,'*',5);p.fconst(12,1);f(3,3,'+',12);M.recip(p,6,3)
   read(4,8+j);f(4,4,'*',2);f(3,5,'*',6);f(5,5,'+',5)
   for i,r in enumerate((6,3,5,4)):save(20+4*(j-1)+i,r)
 # 0..4 integrator states. 5 audio. 6..8,11,12,14,15 working registers.
 # Load the next coefficient alongside the preceding arithmetic.
 for i in range(5):read(i,i)
 save(6,9);read(9,19);read(10,8)
 def band(a,b,ofs):
  p.e(f'F6 = F5 - F{b}, R7 = DM({ofs}, I3);')
  p.e(f'F7 = F{a} * F7, R8 = DM({ofs+1}, I3);')
  p.e(f'F6 = F6 * F8, R8 = DM({ofs+2}, I3);')
  p.e(f'F6 = F6 + F7, R11 = DM({ofs+3}, I3);')
  f(7,6,'+',6);f(a,7,'-',a)
  f(8,8,'*',6);f(b,b,'+',8)
  f(11,11,'*',6);f(5,5,'+',11)
 p.iconst(15,255);p.fconst(12,-1);p.fconst(14,1)
 def sample():
  p.ldpost(5,4)
  p.lsh(6,5,-23);p.iop(6,6,'AND',15)
  p.if_(6,'EQ',15,lambda:p.iconst(5,0),kind='i')
  f(6,5,'-',0);f(6,6,'*',9);f(7,0,'+',6);f(0,7,'+',6)
  f(7,7,'*',10);f(5,5,'+',7)
  band(1,2,20);band(3,4,24)
  f(5,5,'MAX',12);f(5,5,'MIN',14)
  p.stpost(5,5)
 p.loop_r(13,32,sample)
 for i in range(5):save(i,i)
 read(9,6)


def panel(t):
 # Logarithmic display coordinates. Evaluate the bilinear magnitude using
 # the same warped frequencies and gains as the SHARC code above.
 from math import log10
 def arr(name,typ,seq):
  return 'static const '+typ+' '+name+'[]={'+','.join(map(str,seq))+'};\n'
 def fmt(v):
  hz=freq(v)
  return str(round(hz)) if hz<1000 else f'{hz/1000:.1f}K'
 vs=range(128)
 def text(name,fn):return arr(name,'char *const',['"'+fn(v)+'"' for v in vs])
 result=text('eqdb',lambda v:f'{db(v):+.1f}' if v!=64 else '0.0')
 result+=text('eqhz',fmt)+text('eqq',lambda v:f'{q(v):.2f}')
 result+=arr('eg','u16',[round(1024*10**(db(v)/20)) for v in vs])
 result+=arr('ei','u16',[round(1024*10**(-db(v)/20)) for v in vs])
 result+=arr('eqsq','u16',[round(128*q(v)**2) for v in vs])
 result+=arr('ew','short',[round(64*log2(warp(v))) for v in vs])
 result+=arr('ex','short',[round(64*log2(warp(x*127/96))) for x in range(97)])
 result+=arr('shelf','u32',[round(1024*2**(d/32)) for d in range(-256,257)])
 result+=arr('bell','u32',[min(500000,round(1024*(2**(d/32)+2**(-d/32)-2))) for d in range(320)])
 result+=arr('decibels','short',[round(640*log10((128+v)/128)) for v in vs])
 (t/'eq70.h').write_text(result)

