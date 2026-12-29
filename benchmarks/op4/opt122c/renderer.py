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
  f(5,14,'-',4);f(4,4,'MAX',5)
 def periodic():
  # Wave 0/4/5 share the exact same interpolation and phase reduction.
  def sin_family():
   sine(False)
   def shape():test(4,lambda:f(4,4,'MAX',14),absolute)
   p.ifz(8,'NE',shape)
  # Partition 0..7 by width. Only 0, 4 and 5 need the sine table.
  low=p.label('low');sn=p.label('sin');done=p.label('shape')
  half=p.label('half');pw=p.label('pulse')
  p.iconst(12,3);p.e('COMP(R8, R12);');p.jump('LT',low);p.jump('EQ',half)
  p.iconst(12,6);p.e('COMP(R8, R12);');p.jump('LT',sn)
  test(6,lambda:p.fconst(6,.25),lambda:p.fconst(6,.125))
  p.jump('',pw);p.place(half);p.fconst(6,.5);p.place(pw)
  p.if_(4,'LT',6,lambda:p.fconst(4,1),lambda:p.fconst(4,-1))
  p.jump('',done);p.place(low)
  p.e('R8 = PASS R8;');p.jump('EQ',sn)
  p.fconst(12,2);f(4,4,'*',12);f(4,4,'-',15)
  def tri():
   absolute();p.fconst(12,2);f(4,4,'*',12);f(4,15,'-',4)
  p.iconst(12,1);p.if_(8,'EQ',12,tri,kind='i')
  p.jump('',done);p.place(sn);sin_family();p.place(done)
 def noise(i):
  # One PRNG advance per noise operator, still in D C B A order.
  p.ldi(4,28,3)
  for k in (13,-17,5):
   p.lsh(5,4,k);p.xor(4,4,5,12)
  p.sti(28,3,4);p.iconst(12,-31);p.float_(4,4,12)
  def pink():
   p.fconst(12,.1848);f(7,4,'*',12)
   for k,(a,b) in enumerate(((.99765,.099046),(.963,.2965164),(.57,1.05269))):
    pos=32+3*i+k
    p.ldi(5,pos,3);p.fconst(12,a);f(5,5,'*',12)
    p.fconst(12,b);f(6,4,'*',12);f(5,5,'+',6);p.sti(pos,3,5);f(7,7,'+',5)
   p.fconst(12,.23);f(4,7,'*',12)
   p.fconst(12,-1);f(4,4,'MAX',12);f(4,4,'MIN',15)
  p.iconst(12,9);p.if_(8,'EQ',12,pink,kind='i')
 def body(fast):
  serial=fast=='serial'
  if not serial:p.fconst(10,0)
  for i in range(3,-1,-1):
   s=6*i;b=60+10*i
   # Both noise and muted oscillators must retain phase and feedback history.
   p.ldi(2,s,3);p.ld(6,addr(b));f(6,2,'+',6)
   p.if_(6,'GE',15,lambda:f(6,6,'-',15));p.sti(s,3,6)
   def audible():
    if serial:
     if i==3:p.fconst(4,0)
     else:f(4,4,'*',11)
    else:
     p.fconst(4,0)
     for j in range(i+1,4):
      p.ldi(5,6*j+1,3);p.ld(6,addr(48+3*i+j-1));f(5,5,'*',6);f(4,4,'+',5)
     f(4,4,'*',11)
    p.ldi(5,s+1,3);p.ldi(6,s+2,3);p.sti(s+2,3,5);f(5,5,'+',6)
    p.ld(6,addr(b+7));f(5,5,'*',6);f(4,4,'+',5);f(4,4,'+',2)
    fraction(fast)
    if fast:sine(True)
    else:periodic()
   def save_history():
    p.ldi(5,s+1,3);p.sti(s+2,3,5)
   if fast:
    p.ld(14,addr(b+6));p.ifz(14,'EQ',lambda:(save_history(),p.fconst(4,0)),audible)
   else:
    p.ld(8,addr(100+i));p.iconst(12,8)
    p.if_(8,'GE',12,lambda:(save_history(),noise(i)),audible,kind='i')
   # Coefficient a has the exact bit pattern 1.0 only for OFF (index 64).
   # Use the current coefficient after slew, never the future target.
   p.ldi(5,44+i,3);p.sti(44+i,3,4);p.ld(7,addr(108+3*i))
   def filter_on():
    f(4,4,'*',7);p.ld(7,addr(109+3*i));f(5,5,'*',7);p.ldi(6,48+i,3)
    f(4,4,'+',5);p.ld(7,addr(110+3*i))
    f(6,6,'*',7);f(4,4,'+',6)
   p.if_(7,'NE',15,filter_on,kind='i')
   p.sti(48+i,3,4)
   p.ldi(5,s+3,3)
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
   p.ldi(0,s+4,3);p.ifz(0,'EQ',rising,decay)
   p.sti(s+3,3,5)
   if not serial or not i:
    p.ldi(7,24+i,3)
    if not fast:
     def slew():
      f(6,6,'-',7);p.fconst(12,1/96);f(6,6,'MIN',12)
      p.fconst(12,-1/96);f(6,6,'MAX',12);f(7,7,'+',6);p.sti(24+i,3,7)
     p.ld(6,addr(b+8));p.if_(6,'NE',7,slew,kind='i')
    f(6,15,'-',5);f(6,6,'*',7);f(5,5,'+',6)
   if not fast:p.ld(12,addr(b+6))
   f(5,5,'*',14 if fast else 12);f(4,4,'*',5);p.sti(s+1,3,4)
   if not serial:
    p.ld(6,addr(44+i));f(4,4,'*',6);f(10,10,'+',4)
  if serial:p.fpass(10,4)
  p.fconst(12,.25*trim);f(10,10,'*',12);p.ifz(13,'EQ',lambda:p.fconst(10,0));p.stpost(4,10)
 def loop(path):p.loop_r(9,32,lambda:body(path))
 def settled():
  p.iconst(8,0);p.ld(0,addr(0))
  p.ifz(0,'EQ',lambda:loop('serial'),lambda:loop(True))
 def general():
  p.iconst(14,0);loop(False)
 p.ifz(9,'EQ',settled,general)
