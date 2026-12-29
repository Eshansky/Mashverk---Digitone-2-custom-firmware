"""Tape control and audio for the 48 kHz voice insert. Block rate 1500 Hz.
The random source drives transport and wear only. No additive audio noise.
All persistent state lives in the current 64-word voice. I2 points to its base.
"""
from opt101 import HISTORY,STRIDE

def emit(g,scale,rng):
 f=g.fop;e=g.e;c=g.iconst;fc=g.fconst;i=g.iop
 L=lambda d,k:g.ldi(d,k,2)
 T=lambda k,r:g.sti(k,2,r)
 def mul(d,s,k):fc(12,k);f(d,s,'*',12)
 def add(d,s,k):fc(12,k);f(d,s,'+',12)
 def chase(d,slot,amount):
  L(13,slot);f(d,d,'-',13);mul(d,d,amount);f(d,d,'+',13);T(slot,d)
 def init():
  # New owner and recovery from MIX=0 start on the requested settings.
  for k,j in [(39,3),(40,2),(41,4),(42,5)]:
   scale(0,j);T(k,0)
  L(0,17);c(12,64);i(0,12,'-',0);c(12,-6);g.float_(0,0,12);T(38,0)
  fc(0,1);T(44,0)
 L(0,31);g.ifz(0,'EQ',init)
 # Smoothstep triangular trajectories. Small independent speed errors, once
 # filtered, change period slowly. Only delay changes the pitch.
 c(7,0)
 for j,rate,span,pole,jitter in [(0,.47,88,.006,5.0),(1,7.83,6,.052,2.1)]:
  rng();chase(0,34+j,pole);mul(0,0,jitter)
  fc(12,-.42);f(0,0,'MAX',12);fc(12,.42);f(0,0,'MIN',12)
  add(0,0,1);mul(0,0,rate*2**32/1500);g.trunc(0,0)
  L(12,24+j);i(0,12,'+',0);T(24+j,0)
  c(12,-31);g.float_(0,0,12);c(12,0x7fffffff);i(0,0,'AND',12)
  mul(1,0,-2);add(1,1,3);f(0,0,'*',0);f(0,0,'*',1)
  scale(1,j);f(1,1,'*',1);mul(1,1,span);f(0,0,'*',1);f(7,7,'+',0)
 L(6,23);L(0,31)
 c(12,0);g.float_(1,0,12);f(7,7,'MIN',1)
 c(12,32);i(0,12,'+',0);c(12,128);g.if_(0,'GT',12,lambda:c(0,128),kind='i');T(31,0)
 f(7,7,'-',6);fc(12,.35);e('F7 = CLIP F7 BY F12;')
 f(0,7,'+',6);T(23,0);mul(7,7,1/32)
 # A rounded dent in level and bandwidth. Depth is continuous across all
 # values. The evolving wear pattern does not change with encoder movement.
 rng()
 for _ in range(7):f(0,0,'*',0)
 L(1,36);mul(1,1,.972);f(0,0,'MAX',1);T(36,0);chase(0,32,.145)
 scale(1,5);chase(1,42,.065);mul(2,1,.62);add(2,2,.38);f(1,1,'*',2);f(2,0,'*',1)
 mul(0,2,-.84);add(0,0,1);T(33,0)
 # Bias is in -63/64..1 with positive meaning underbiased (brighter).
 L(3,17);c(12,64);i(3,12,'-',3);c(12,-6);g.float_(3,3,12);chase(3,38,.06)
 scale(4,3);chase(4,39,.05)
 # Bias changes both record EQ and drive. Tilt is ramped inside the block.
 mul(1,4,.26);add(1,1,.61);f(1,1,'*',3)
 L(0,31);c(12,32);g.if_(0,'EQ',12,lambda:T(48,1),kind='i')
 L(0,48);T(48,1);f(1,1,'-',0);mul(1,1,1/32);T(49,1);T(50,0)
 # Cubic knee, flat derivative at both limits. Changing Bias moves the knee.
 mul(0,3,.28);add(0,0,1);mul(1,4,3.5);add(1,1,2.1);f(1,1,'*',4);f(1,1,'*',0)
 f(9,1,'*',1);mul(9,9,-1/3)
 mul(0,1,.007);add(0,0,.01);f(0,0,'*',1);add(0,0,1)
 L(12,33);f(0,0,'*',12);T(37,0)
 L(12,44);f(0,0,'-',12);mul(0,0,1/32);T(45,0)
 mul(0,3,.36);add(0,0,.30);f(0,0,'*',4);T(46,0)
 fc(12,.0625);f(1,1,'MAX',12);e('F0 = RECIPS F1;')
 f(1,1,'*',0);fc(12,2);f(1,12,'-',1);f(0,0,'*',1);T(47,0)
 # Age at the playback head; worn patches briefly lose more top end.
 scale(8,2);chase(8,40,.055)
 mul(0,8,-.92);add(0,0,1);mul(1,2,-.61);add(1,1,1);f(8,0,'*',1)
 scale(10,4);chase(10,41,.055)
 # Private ring and fractional read head. No off-chip sample memory.
 L(14,30);g.lsh(14,14,-18);c(12,15);i(14,14,'AND',12)
 c(12,STRIDE);e('R14 = R14 * R12 (SSI);');c(12,HISTORY+4);i(14,14,'+',12)
 L(0,31);c(12,32);g.seti(1,14);g.if_(0,'EQ',12,lambda:(c(1,0),g.sti(-1,1,1)),kind='i')
 # A: write the cleaned dry signal once to the ring and the saturated signal
 # to the voice buffer. The 32 aligned writes are contiguous even on a wrap.
 # Preserve age in F5. F8 holds tilt, F10 its slope, F4 the DC estimate.
 e('I0 = I5;');g.ipass(5,8)
 L(2,22);L(15,28);L(3,47);L(4,51);L(11,46);L(8,50);L(10,49)
 c(12,511);i(0,2,'AND',12);i(0,14,'+',0);g.seti(3,0)
 # With a fixed integer delay a window advances one sample per iteration.
 # Cache the preceding sample in R14. Fractional phase still advances in F6,
 # with the same FP operations as the general path, never as a new ramp.
 c(12,0);f(6,6,'MAX',12);g.trunc(0,6);g.float_(1,0,12)
 g.lsh(0,0,2);i(0,2,'-',0);c(12,511);i(0,0,'AND',12)
 c(12,384);e('COMP(R0,R12);');g.jump('GT','ring_general')
 i(12,14,'+',0);g.seti(1,12)
 # The trajectory is monotone. For delays <=94, an f32 addition rounds
 # by <=2^-18 samples. Use a 2^-11 guard, more than 32 steps of error.
 # A zero increment is exact, including stationary integer delays.
 g.ifz(7,'EQ',lambda:g.jump('','ring_safe'))
 f(13,6,'-',1);mul(0,7,32);f(0,13,'+',0)
 fc(12,2**-11);e('COMP(F0,F12);');g.jump('LT','ring_general')
 fc(12,1-2**-11);e('COMP(F0,F12);');g.jump('GT','ring_general')
 g.place('ring_safe')
 g.ipass(2,1);g.ldi(14,-1,1)
 def record(fast):
  end='tape_stream_end' if fast else 'tape_general_end'
  e(f'LCNTR = 32, DO {end} UNTIL LCE;')
  e('R1 = DM(I4,M6);');c(12,0x7f800000);i(0,1,'AND',12);e('COMP(R0,R12);');e('IF EQ R1 = R1 - R1;')
  e('F8 = F8 + F10, DM(I3,M6) = R1;')
  if fast:
   f(1,6,'-',2)
   e('F6 = F6 + F7, R13 = DM(I1,M6);')
   f(0,14,'-',13);g.ipass(14,13)
  else:
   c(12,0);f(6,6,'MAX',12);g.trunc(0,6);g.float_(1,0,12)
   f(1,6,'-',1)
   g.lsh(0,0,2);i(0,2,'-',0);c(12,511);i(0,0,'AND',12)
   i(12,14,'+',0);g.seti(1,12);g.ldi(13,0,1)
   c(12,4);i(2,12,'+',2)
   e('F6 = F6 + F7, R0 = DM(-1, I1);')
   f(0,0,'-',13)
  f(0,0,'*',1);f(13,13,'+',0)
  f(0,13,'-',15);mul(1,0,.24);f(15,15,'+',1)
  f(0,0,'*',8);f(13,13,'+',0)
  e('F13 = CLIP F13 BY F3;')
  f(0,13,'*',13);f(0,0,'*',9);f(0,0,'*',13);f(13,13,'+',0)
  f(0,13,'*',13);f(0,0,'-',4);mul(12,0,.002);f(4,4,'+',12)
  f(0,0,'*',11);f(13,13,'+',0)
  g.raw(end+':');g.stpost(5,13)
 record(True)
 L(2,22);c(12,128);i(2,12,'+',2)
 g.jump('','record_done')
 g.place('ring_general')
 record(False)
 g.place('record_done')
 T(28,15);T(51,4);T(50,8)
 # At the end of a 128-float ring I3 points 512 bytes past its start.
 def wrap():
  e('R14 = I3;');c(12,512);i(14,14,'-',12);g.seti(1,14)
  g.ldi(1,-1,3);g.sti(-1,1,1)
 c(12,511);i(0,2,'AND',12);g.ifz(0,'EQ',wrap)
 c(12,1023);i(2,2,'AND',12);T(22,2)
 # B: playback head, age, wear and wet/dry blend. No extra buffer.
 e('I4 = I0;');e('I5 = I0;')
 e('R0 = I3;');c(12,128);i(0,0,'-',12);g.seti(3,0)
 g.ipass(8,5);L(3,26);L(4,27);L(1,43);L(10,41);L(11,19);L(12,21);L(14,44);L(15,45)
 fc(6,.0124);fc(7,.92);fc(2,.15);fc(9,.57)
 e('LCNTR = 32, DO playback_end UNTIL LCE;')
 e('F0 = F3 * F6, R13 = DM(I4,M6);')
 f(1,1,'+',0)
 f(0,3,'*',7);f(0,0,'+',1);f(0,13,'-',0);f(0,0,'*',6);f(3,3,'+',0)
 # Keep LP intact. F5 is needed for the mix, so load dry only after F5 is free.
 f(0,3,'*',9);f(5,1,'*',2);f(0,0,'-',5);f(0,0,'*',10);e('F13 = F13 + F0, R5 = DM(I3,M6);')
 f(0,13,'-',4);f(0,0,'*',8);f(4,4,'+',0)
 f(14,14,'+',15);f(13,4,'*',14);f(11,11,'+',12)
 f(13,13,'-',5);f(13,13,'*',11);f(13,13,'+',5)
 g.raw('playback_end:');g.stpost(5,13)
 L(0,37);T(44,0);T(43,1);T(26,3);T(27,4);g.jump('','endfx')
