"""OP-4 render loop, compatible with the existing coefficient decoder and voice state.
F15 is unity throughout, R8 is zero on the all-sine paths and the wave number otherwise.
F14 stays zero on the multi-wave path. On the fast sine paths F14 holds LEV.
I3, I4 and I5 retain their HW121 meanings. No new persistent state.
"""
import fast81
from dnfw.waverider import dsp as D

def render(p,L,trim):
 def addr(j):return D.MNM_RENDER_DM+4*j
 p.ld(0,L.C['buf']);p.seti(4,0)
 p.e('R0 = I3;');p.iconst(12,96);p.iop(0,12,'+',0);p.seti(3,0)
 p.iconst(9,0)
 for i in range(4):
  p.ld(0,addr(100+i));p.iop(9,9,'OR',0)
  p.ld(0,addr(68+10*i));p.ldi(1,24+i,3);p.iop(0,0,'-',1);p.iop(9,9,'OR',0)
 p.ld(11,addr(41));p.ldi(13,31,3)
 p.fconst(15,1)
 f=p.fop
 def test(n,yes,no):
  p.iconst(12,n);p.if_(8,'EQ',12,yes,no,kind='i')
 def fraction(fast):
  p.trunc(0,4)
  p.float_(1,0,8 if fast else 14)
  p.if_(4,'LT',1,lambda:f(1,1,'-',15))
  f(4,4,'-',1)
 def sine(fast):
  p.fconst(12,256);f(4,4,'*',12)
  f(4,4,'MAX',8 if fast else 14)
  p.fconst(12,256-.001);f(4,4,'MIN',12)
  p.trunc(0,4)
  p.float_(1,0,8 if fast else 14);f(1,4,'-',1)
  p.lsh(0,0,2);p.iconst(12,fast81.SINE);p.iop(0,12,'+',0);p.seti(1,0)
  p.ldi(2,0,1);p.ldi(3,1,1)
  f(3,3,'-',2);f(3,1,'*',3);f(4,2,'+',3)
 def absolute():
  p.e('F4 = ABS F4;')
 def periodic():
  # Wave 0/4/5 share the exact same interpolation and phase reduction.
  def sin_family():
   sine(False)
   def shape():test(4,lambda:f(4,4,'MAX',14),absolute)
   p.ifz(8,'NE',shape)
  # The zero waveform is common on the first block during CENV slew.
  # Partition 0..7 by width. Only 0, 4 and 5 need the sine table.
  low=p.label('low');sn=p.label('sin');done=p.label('shape')
  half=p.label('half');pw=p.label('pulse')
  p.iconst(12,3);p.e('COMP(R8, R12);');p.jump('LT',low);p.jump('EQ',half)
  p.iconst(12,6);p.e('COMP(R8, R12);');p.jump('LT',sn)
  test(6,lambda:p.fconst(6,.25),lambda:p.fconst(6,.125))
  p.jump('',pw);p.place(half);p.fconst(6,.5);p.place(pw)
  p.if_(4,'LT',6,lambda:p.fconst(4,1),lambda:p.fconst(4,-1))
  p.jump('',done);p.place(low);p.e('R8 = PASS R8;');p.jump('EQ',sn)
  p.fconst(12,2);f(4,4,'*',12);f(4,4,'-',15)
  def tri():
   absolute();p.fconst(12,2);f(4,4,'*',12);f(4,15,'-',4)
  p.iconst(12,1);p.if_(8,'EQ',12,tri,kind='i')
  p.jump('',done);p.place(sn);sin_family();p.place(done)
 # The stage is private to this renderer for the duration of its call.
 pinktab=(.1848,.99765,.099046,.963,.2965164,.57,1.05269,.23)
 def noise(i):
  # Keep the D,C,B,A PRNG sequence. Fold the taps into parallel loads.
  p.ldi(4,28,3)
  for k in (13,-17,5):
   p.lsh(5,4,k);p.e('R4 = R4 XOR R5;')
  p.iconst(12,-31);p.e('F0 = FLOAT R4 BY R12, DM(28, I3) = R4;')
  p.fpass(4,0)
  def pink():
   p.iconst(12,0x2e5260);p.seti(1,12)
   p.ldi(5,0,1)
   p.e('F7 = F0 * F5, R5 = DM(1, I1);')
   p.ldi(1,32+3*i,3)
   for k in range(3):
    pos=32+3*i+k
    p.e(f'F1 = F1 * F5, R5 = DM({2*k+2}, I1);')
    p.e(f'F6 = F0 * F5, R5 = DM({2*k+3}, I1);')
    if k!=2:p.e(f'F2 = F1 + F6, R1 = DM({pos+1}, I3);')
    else:f(2,1,'+',6)
    p.e(f'F7 = F7 + F2, DM({pos}, I3) = R2;')
   f(4,7,'*',5);p.e('F4 = CLIP F4 BY F15;')
  p.iconst(12,9);p.if_(8,'EQ',12,pink,kind='i')
 def body(fast):
  serial=fast=='serial'
  if not serial:p.fconst(10,0)
  for i in range(3,-1,-1):
   s=6*i;b=60+10*i
   # Both noise and muted oscillators must retain phase and feedback history.
   p.ldi(2,s,3);p.ld(6,addr(b));f(6,2,'+',6)
   if not fast:p.ld(8,addr(100+i))
   p.e('COMP(F6, F15);');p.e('IF GE F6 = F6 - F15;')
   if fast:p.sti(s,3,6)
   def audible():
    # When AMT and this operator's feedback are both zero, only the
    # oscillator phase enters the lookup. Keep its history and wrapping.
    unmodulated=not fast
    if unmodulated:
     start=p.label('modulated');ready=p.label('lookup')
     p.ld(0,addr(b+7));p.iop(1,0,'OR',11);p.jump('NE',start)
     save_history();p.fpass(4,2)
     p.if_(4,'GE',15,lambda:f(4,4,'-',15))
     p.jump('',ready);p.place(start)
    if serial:
     if i==3:p.fconst(4,0)
     else:f(4,4,'*',11)
    else:
     if i==3:p.fconst(4,0)
     else:
      p.ldi(5,6*(i+1)+1,3)
      for j in range(i+1,4):
       p.ld(6,addr(48+3*i+j-1))
       d=4 if j==i+1 else 5
       if j==3:f(d,5,'*',6)
       elif d==4:p.e(f'F4 = F5 * F6, R5 = DM({6*(j+1)+1}, I3);')
       else:f(d,5,'*',6)
       if d==5:
        if j<3:p.e(f'F4 = F4 + F5, R5 = DM({6*(j+1)+1}, I3);')
        else:f(4,4,'+',5)
      f(4,4,'*',11)
    # The general path already loaded this operator's FB into R0.
    # Store the old feedback tap before the adder updates R5.
    p.ldi(5,s+1,3);p.ldi(6,s+2,3)
    if unmodulated:
     p.e(f'F5 = F5 + F6, DM({s+2}, I3) = R5;');f(5,5,'*',0)
    else:
     p.sti(s+2,3,5);f(5,5,'+',6);p.ld(6,addr(b+7));f(5,5,'*',6)
    f(4,4,'+',5);f(4,4,'+',2)
    fraction(fast)
    if unmodulated:p.place(ready)
    if fast:sine(True)
    else:periodic()
   def save_history():
    p.ldi(5,s+1,3);p.sti(s+2,3,5)
   if fast:
    p.ld(14,addr(b+6));p.ifz(14,'EQ',lambda:(save_history(),p.fconst(4,0)),audible)
   else:
    tonal=p.label('tonal');nextop=p.label('nextop')
    p.iconst(12,8);p.e(f'COMP(R8, R12), DM({s}, I3) = R6;')
    p.jump('LT',tonal);save_history();noise(i);p.jump('',nextop)
    p.place(tonal);audible();p.place(nextop)
   # Coefficient a has the exact bit pattern 1.0 only for OFF (index 64).
   # Use the current coefficient after slew, never the future target.
   p.ld(7,addr(108+3*i))
   p.e(f'COMP(R7, R15), R5 = DM({44+i}, I3);')
   p.sti(44+i,3,4)
   noflt=p.label('flat');p.jump('EQ',noflt)
   def filter_on():
    f(4,4,'*',7);p.ld(7,addr(109+3*i));p.e(f'F5 = F5 * F7, R6 = DM({48+i}, I3);')
    f(4,4,'+',5);p.ld(7,addr(110+3*i))
    f(6,6,'*',7);f(4,4,'+',6)
   filter_on();p.place(noflt)
   p.sti(48+i,3,4)
   def attack():
    p.ld(6,addr(b+1));f(5,5,'+',6)
    p.if_(5,'GE',15,lambda:(p.fconst(5,1),p.sti(s+4,3,5)))
   def decay():
    p.ld(6,addr(b+5));f(6,6,'-',5);p.ld(7,addr(b+2));f(6,6,'*',7)
    f(5,5,'+',6);p.ld(6,addr(b+4));f(5,5,'MAX',6)
   def wait():
    p.dec(0);p.sti(s+5,3,0)
   def rising():
    p.ldi(0,s+5,3);p.ifz(0,'NE',wait,attack)
   dec=p.label('dec');done=p.label('ad')
   p.ldi(0,s+4,3);p.e(f'R0 = PASS R0, R5 = DM({s+3}, I3);')
   p.jump('NE',dec);rising();p.jump('',done);p.place(dec);decay();p.place(done)
   if serial and i:p.sti(s+3,3,5)
   if not serial or not i:
    p.e(f'F3 = F15 - F5, R7 = DM({24+i}, I3);')
    if not fast:
     def slew():
      f(6,6,'-',7);p.fconst(12,1/96);p.e('F6 = CLIP F6 BY F12;');f(7,7,'+',6);p.sti(24+i,3,7)
     level=p.label('level');p.ld(6,addr(b+8))
     p.e(f'COMP(R6, R7), DM({s+3}, I3) = R5;');p.jump('EQ',level);slew();p.place(level)
    else:p.sti(s+3,3,5)
    f(6,3,'*',7);f(5,5,'+',6)
   if not fast:p.ld(12,addr(b+6))
   f(5,5,'*',14 if fast else 12);f(4,4,'*',5)
   if serial:p.sti(s+1,3,4)
   else:
    p.ld(6,addr(44+i));p.e(f'F4 = F4 * F6, DM({s+1}, I3) = R4;');f(10,10,'+',4)
  if serial:p.fpass(10,4)
  p.fconst(12,.25*trim);f(10,10,'*',12);p.e('R13 = PASS R13;');p.e('IF EQ R10 = R10 - R10;')
  p.stpost(4,10)
 def loop(path):p.loop_r(9,32,lambda:body(path))
 def settled():
  p.iconst(8,0);p.ld(0,addr(0))
  p.ifz(0,'EQ',lambda:loop('serial'),lambda:loop(True))
 def general():
  p.iconst(14,0)
  for j,a in enumerate(pinktab):
   p.fconst(12,a);p.st(0x2e5260+4*j,12)
  loop(False)
 p.ifz(9,'EQ',settled,general)
 p.e('R0 = I3;');p.iconst(12,96);p.iop(0,0,'-',12);p.seti(3,0)
def center(src):
 import re
 def sub(m):
  k=int(m[1])-24
  assert -32<=k<=31
  return f'DM({k}, I3)'
 return re.sub(r'DM\((\d+), I3\)',sub,src)
