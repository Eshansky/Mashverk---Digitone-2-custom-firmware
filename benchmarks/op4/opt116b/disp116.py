"""Dual cascades, four lossless lattice sections per band. 0x5000 is transport only."""
from voice116 import *
import inspect, math
TAB=FX+0x2000
def coeffs():
 result=[]
 for k in range(2):
  for n in range(128):
   if k==0:
    w=math.tau*round(45*(14000/45)**(n/127))/48000
    a=-math.cos(w)
   else:
    t=math.tan(math.pi*round(35*(6000/35)**(n/127))/48000)
    a=(1-t)/(1+t)
   result.extend([a,math.sqrt(1-a*a)])
 return struct.pack('<512f',*result)
def disp(end):
 g=z.start('disperse');c=g.iconst;fc=g.fconst;f=g.fop
 # This scratch is not persistent. Do not touch the old state at 29 and 30.
 used=[22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,39]
 for k in used:g.ldi(0,k,2);g.st(0x2e5260+4*(k-22),0)
 def rd(r,k):
  if k<22:g.ldi(r,k,2)
  else:g.ld(r,0x2e5260+4*(k-22))
 def wr(k,r):g.st(0x2e5260+4*(k-22),r)
 def cn(r,op,value):fc(12,value);f(r,r,op,12)
 def scale(r,k):
  rd(r,k+11);c(12,0);g.float_(r,r,12);cn(r,'*',1/127)
 # I4/I5 are the track pointers. Generate the rotations once per block.
 for h in (0,1):
  for b in (0,1):
   rd(0,11+4*h+b);c(12,127);g.iop(0,0,'AND',12)
   g.lsh(0,0,3);c(12,TAB+1024*b);g.iop(0,12,'+',0);g.seti(1,0)
   for j in (0,1):
    g.ldi(0,j,1);g.st(0x2e52d0+4*(h*4+2*b+j),0)
  scale(4,h*4+2);cn(4,'*',4)
  for j in range(4):
   g.fpass(0,4)
   if j:cn(0,'-',j)
   cn(0,'MAX',0);cn(0,'MIN',1);wr(40+4*h+j,0)
 scale(4,3);wr(48,4)
 # I1 points at the middle of the existing stage scratch area. All offset
 # addressing in combined instructions is within the signed six-bit range.
 c(0,0x2e5260+4*18);g.seti(1,0)
 rd(14,19);rd(15,21)
 e=g.e
 e('LCNTR = 32, DO dlast UNTIL LCE;')
 g.ldpost(0,4);e('F13 = PASS F0, R1 = DM(-17, I1);')
 for h in (0,1):
  # F4=k2, F5=s2, F6=k1, F7=s1. Keep R9 (voice index) and
  # F13..15 (dry signal and wet ramp) out of the section math.
  for k in range(4):g.ldi(4+((k+2)%4),10+4*h+k,1)
  for j in range(4):
   n=4*h+j
   a,b=[k-40 for k in used[2*n:2*n+2]]
   e(f'F8 = F0 * F4, R2 = DM({a}, I1);')
   e('F12 = F1 * F5;')
   e('F10 = F0 * F5, F8 = F8 + F12;')
   e('F12 = F1 * F4;')
   e('F12 = F2 * F7, F3 = F10 - F12;')
   e('F11 = F3 * F6;')
   e('F10 = F3 * F7, F1 = F11 + F12;')
   e(f'F12 = F2 * F6, DM({b}, I1) = R1;')
   e(f'F8 = F8 - F0, R3 = DM({n}, I1);')
   if n<7:e(f'F8 = F8 * F3, R1 = DM({used[2*n+3]-40}, I1);')
   else:e('F8 = F8 * F3;')
   e('F2 = F10 - F12;')
   e(f'F0 = F0 + F8, DM({a}, I1) = R2;')
  if h==0:
   e('F0 = F0 - F13, R3 = DM(8, I1);')
   f(0,0,'*',3);f(0,0,'+',13)
 f(14,14,'+',15);f(0,0,'-',13);f(0,0,'*',14);f(0,0,'+',13)
 g.raw('dlast:');g.stpost(5,0)
 for k in used:g.ld(0,0x2e5260+4*(k-22));g.sti(k,2,0)
 g.jump_abs('',end,'return to shared FX')
 return asm(g,'disperse',FX)
