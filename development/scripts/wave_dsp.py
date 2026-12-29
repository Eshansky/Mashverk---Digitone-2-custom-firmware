"""WAVE. Scratch 0..127, persistent voice state 0..12 and cached table/key 13..54, OSC2 phase 55, same stride as OP-4."""
from dnfw.perc import program as P,machines as M
from op4_native import dsp
from wave_layout import slots
# L1, after the return stub and before HW50's mono buffers.
BANK=0x2e1000
CACHE=BANK+9216
ENTRY=320
NEXT=CACHE+2*ENTRY
assert NEXT+4<=dsp.SHFT_STATE_DM
def wave(p,L,base,sine,trim=1.0):
 C=L.C
 a=dsp.MNM_RENDER_DM
 def addr(k):return a+4*k
 def get(r,k):p.ld(r,addr(k))
 def put(k,r):p.st(addr(k),r)
 def read(r,k):p.ldi(r,k,3)
 def save(k,r):p.sti(k,3,r)
 f=p.fop
 def c(r,op,x):p.fconst(12,x);f(r,r,op,12)
 def m(r,op,k):get(12,k);f(r,r,op,12)
 def inv(r):p.fconst(12,1);f(r,12,'-',r)
 def ptr(i,x):p.iconst(12,x);p.seti(i,12)
 def eq(k,x,fn,other=None):
  get(0,k);p.iconst(12,x);p.if_(0,'EQ',12,fn,other,kind='i')
 def absolute(r):p.iconst(12,0x7fffffff);p.iop(r,r,'AND',12)
 p.ld(9,C['t']);P.t146(p,10,9)
 import frame48
 import retrigger91
 retrigger91.prepare(p,L,3)
 for j,slot in enumerate(slots[:22]):
  frame48.fetch(p,slot)
  if j in (8,15):
   p.iconst(12,127<<8);p.iop(4,4,'MIN',12);p.iconst(12,-8);p.float_(4,4,12)
   c(4,'-',64);put(j,4);continue
  p.lsh(4,4,-8)
  p.iconst(12,{16:3,23:1,24:100}.get(j,127));p.iop(4,4,'MIN',12)
  if j not in (9,13,16,23,28,29,31):
   p.iconst(12,0);p.float_(4,4,12)
   if j==24:c(4,'*',.03);c(4,'+',.5);p.trunc(4,4)
   elif j in (3,4,18,19):
    c(4,'-',64)
    c(4,'*',1/64)
   elif j==14:
    c(4,'*',1/64);p.fconst(12,1)
    p.if_(4,'GT',12,lambda:(c(4,'-',1),c(4,'*',.42),c(4,'+',1)))
   else:c(4,'*',1/127)
  put(j,4)
 retrigger91.commit(p,L,slots[:22])
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12);put(46,12)
 M.v(p,0,'on');p.iconst(11,3)
 def fresh():
  p.iconst(4,0)
  for k in range(13):save(k,4)
  save(55,4);p.iconst(4,-1);save(45,4)
  p.iconst(12,0x513da92f);p.iop(4,12,'+',9);save(2,4)
  p.iconst(4,3);M.vs(p,'on',4)
 p.if_(0,'NE',11,fresh,kind='i')
 def trig():
  p.iconst(4,0)
  for k in (0,1,3,4,5,6,7,8,9,10,55):save(k,4)
  p.iconst(4,1);save(11,4)
 p.ld(0,C['trig']);p.ifz(0,'NE',trig)
 p.ld(8,C['lev']);m(8,'+',8);c(8,'-',69);c(8,'*',1/12)
 M.exp2(p,L,8,8);c(8,'*',440/48000);c(8,'MIN',.45);put(32,8)
 # SPEC bandwidth depends on OSC1 only. TUNE2 and SYNC are local to OSC2.
 M.recip(p,4,8);c(4,'*',.44);c(4,'MIN',17);put(35,4)
 get(5,15);c(5,'*',1/12)
 M.exp2(p,L,5,5);m(5,'*',32);c(5,'MIN',.45);put(34,5)
 # Integer ratios at 0,18,36,54,73,91,109,127. Only the middle interval has 19 steps.
 get(0,9);p.iconst(12,0);p.float_(4,0,12)
 p.fpass(5,4);c(5,'-',54);c(5,'MAX',0);c(5,'MIN',19);c(5,'*',1/19)
 f(4,4,'-',5);c(4,'*',1/18);c(4,'+',1);put(33,4)
 get(0,13);p.iconst(12,0);p.float_(4,0,12);c(4,'*',1/128)
 p.iconst(12,64)
 p.if_(0,'GT',12,lambda:(c(4,'-',.5),c(4,'*',64/63),c(4,'+',.5)),kind='i')
 put(13,4)
 # Signed shift in multiples of f0. Keep the oscillator continuous through zero.
 get(5,6);c(5,'*',127);c(5,'+',.5);p.trunc(5,5);p.iconst(12,0);p.float_(5,5,12);c(5,'-',64)
 p.fconst(12,0);p.if_(5,'GT',12,lambda:c(5,'*',64/63))
 c(5,'*',1/128);get(4,35);f(4,4,'-',5);c(4,'MIN',16);put(35,4)
 m(5,'*',32);put(23,5)
 read(4,12);p.iop(0,4,'OR',5);p.ifz(0,'NE',lambda:p.iconst(0,1));put(24,0)
 # The retired P-I scratch is 16 rows of 32 quadrature samples.
 assert dsp.PI_SCRATCH_BYTES>=16*128
 p.ld(0,C['t']);p.lsh(0,0,7);p.iconst(12,dsp.PI_SCRATCH_DM);p.iop(0,12,'+',0);put(25,0)
 get(5,7);c(5,'*',.53);put(26,5)
 # Exact cache key includes the pitch-dependent spectral limit.
 get(12,46);p.iconst(0,52);p.iop(12,12,'+',0);put(47,12)
 p.iconst(6,0)
 keys=(*range(6),24,35)
 for i,k in enumerate(keys):
  get(5,k);read(4,45+i);save(45+i,5);p.iop(4,4,'-',5);p.iop(6,6,'OR',4)
 def rebuild():
  get(4,1);c(4,'*',2.90689);M.exp2(p,L,4,4);c(4,'*',2);put(36,4)
  get(4,2);f(4,4,'*',4);c(4,'*',8.5);c(4,'+',.28);M.recip(p,4,4);put(37,4)
  # Segment index 0..6. The last interval has 19 steps, the others 18.
  get(4,0);c(4,'*',127);c(4,'+',.5);p.trunc(0,4)
  p.iconst(12,0);p.float_(4,0,12);p.fpass(5,4);c(5,'*',1/18);c(5,'+',.0001)
  c(5,'MIN',6);p.trunc(0,5);p.iconst(12,0);p.float_(5,0,12)
  c(5,'*',18);f(4,4,'-',5);p.iconst(12,6)
  p.if_(0,'EQ',12,lambda:c(4,'*',1/19),lambda:c(4,'*',1/18),kind='i')
  put(38,4)
  p.lsh(0,0,6);p.iconst(12,BANK+8192);p.iop(0,12,'+',0);p.seti(1,0)
  p.ldi(10,0,1);p.ldi(5,16,1);p.iop(5,5,'-',10);put(49,5)
  p.iconst(12,8);p.iop(0,12,'+',0);put(50,0)
  # Freeze the old soft rolloff at the HW40 default, EDGE 108.
  get(5,2);inv(5);c(5,'*',127/45);c(5,'MIN',1);m(5,'*',37);put(37,5)
  p.fconst(5,1/(1.7+9.8*(108/127)**2));put(48,5)
  ptr(4,addr(62));p.fconst(7,0);p.loop_r(9,8,lambda:[p.stpost(4,7) for _ in range(4)])
  p.iconst(11,2)
  def row():
   p.iconst(12,16);p.iop(0,12,'-',8);p.iconst(12,0);p.float_(6,0,12)
   get(4,36);f(4,4,'-',6);m(4,'*',37);f(4,4,'*',4);c(4,'+',1);M.recip(p,4,4);f(4,4,'*',4)
   p.fpass(5,6);c(5,'-',5);c(5,'*',.32);m(5,'*',3);c(5,'+',1);c(5,'MAX',.09);f(5,5,'*',5);f(4,4,'*',5)
   p.fpass(5,6);m(5,'*',48);f(5,5,'*',5);f(5,5,'*',5);c(5,'+',1);M.recip(p,5,5);f(4,4,'*',5)
   get(5,4);p.iconst(12,1);p.iop(0,8,'AND',12)
   p.ifz(0,'EQ',lambda:c(5,'*',-1));c(5,'+',1);f(4,4,'*',5)
   p.ifz(11,'NE',lambda:(get(5,5),inv(5),f(4,4,'*',5)),lambda:p.iconst(11,3))
   p.iconst(12,1);p.iop(11,11,'-',12)
   get(5,35);f(5,5,'-',6);c(5,'*',.5);c(5,'+',.5);c(5,'MIN',1);c(5,'MAX',0);f(4,4,'*',5)
   get(6,38);f(6,6,'*',4);f(4,4,'-',6)
   get(12,50);p.seti(1,12);p.ldi(0,0,1);p.ldi(1,16,1)
   f(4,4,'*',0);f(6,6,'*',1)
   p.iconst(0,4);p.iop(12,12,'+',0);put(50,12)
   f(5,4,'*',4);f(0,6,'*',6);f(5,5,'+',0)
   def mix():
    p.seti(1,10);get(12,49);p.iop(0,12,'+',10);p.seti(2,0);ptr(4,addr(62))
    def point():
     for _ in range(4):
      p.ldpost(0,1);p.ldpost(1,2)
      if p.run:
       f(0,0,'*',4);p.ldi(5,0,4)
      else:
       p.e('F0 = F0 * F4, R5 = DM(0, I4);')
      f(1,1,'*',6);f(5,5,'+',0);f(5,5,'+',1);p.stpost(4,5)
    p.loop_r(9,8,point)
   p.fconst(12,1e-10);p.if_(5,'GT',12,mix)
   p.iconst(12,128);p.iop(10,12,'+',10)
  p.loop_r(8,14,row)
  # Normalize actual energy including phase and overlaps across basis rows.
  ptr(1,addr(62));p.fconst(7,.0016)
  def energy():
   p.ldpost(5,1);f(5,5,'*',5);f(7,7,'+',5)
  p.loop_r(9,32,energy);c(7,'*',1/16)
  p.lsh(4,7,-1);p.iconst(12,0x5f3759df);p.iop(4,12,'-',4)
  f(5,4,'*',4);f(5,5,'*',7);c(5,'*',-.5);c(5,'+',1.5);f(4,4,'*',5)
  # Fixed overtone gain, independent of FUND. Duplicate one period
  # temporarily in the space subsequently reused by oscillator two.
  c(4,'*',.37);ptr(1,addr(62));ptr(4,addr(62));ptr(2,addr(94))
  def scale():
   p.ldpost(5,1);f(5,5,'*',4);p.stpost(4,5);p.stpost(2,5)
  p.loop_r(9,32,scale)
  def hilbert():
   import math
   ptr(1,addr(62));get(0,25);p.seti(4,0)
   def quadrature():
    p.iconst(4,0)
    for k in range(1,16,2):
     p.ldi(5,32-k,1);p.ldi(6,k,1);f(5,5,'-',6)
     c(5,'*',1/(16*math.tan(math.pi*k/32)));f(4,4,'+',5)
    p.ldpost(0,1);p.stpost(4,4)
   p.loop_r(9,32,quadrature)
  get(0,24);p.ifz(0,'NE',hilbert)
  ptr(1,addr(62));get(0,47);p.seti(4,0)
  copy32()
 def copy32():
  def four():
   for _ in range(4):p.ldpost(5,1);p.stpost(4,5)
  p.loop_r(9,8,four)
 # Keep two most recently built spectra in L1. The key compares all eight
 # words exactly, including the bandwidth and the need for quadrature.
 # No phase, envelope, noise or feedback state is shared between voices.
 def shared():
  p.iconst(11,0)
  for entry in (CACHE,CACHE+ENTRY):
   p.ld(6,entry+32);p.iconst(4,1);p.iop(6,6,'-',4)
   for i,k in enumerate(keys):
    get(5,k);p.ld(4,entry+4*i);p.iop(4,4,'-',5);p.iop(6,6,'OR',4)
   p.ifz(6,'EQ',lambda:p.iconst(11,entry+64))
  def hit():
   p.seti(1,11);get(0,47);p.seti(4,0);ptr(2,addr(62))
   def four():
    for _ in range(4):
     p.ldpost(5,1);p.stpost(4,5);p.stpost(2,5)
   p.loop_r(9,8,four)
   get(0,62);put(94,0)
   def copy_q():
    get(0,25);p.seti(4,0);copy32()
   get(0,24);p.ifz(0,'NE',copy_q)
  def miss():
   rebuild()
   p.ld(0,NEXT);p.iconst(11,CACHE)
   p.ifz(0,'NE',lambda:p.iconst(11,CACHE+ENTRY))
   p.iconst(12,1);p.iop(0,12,'-',0);p.st(NEXT,0)
   p.seti(2,11);p.iconst(0,0);p.sti(8,2,0)
   for i,k in enumerate(keys):get(5,k);p.sti(i,2,5)
   p.iconst(12,64);p.iop(11,11,'+',12);p.seti(4,11)
   ptr(1,addr(62));copy32()
   def store_q():
    get(0,25);p.seti(1,0);copy32()
   get(0,24);p.ifz(0,'NE',store_q)
   p.iconst(0,1);p.sti(8,2,0)
  p.ifz(11,'NE',hit,miss)
 def reuse():
  ptr(4,addr(62));get(0,47);p.seti(1,0)
  copy32()
  get(0,62);put(94,0)
 p.ifz(6,'EQ',reuse,shared)
 def rotation():
  # Re-anchor the sin/cos recurrence every block. R7/R8 are the step,
  # R10/R13 the phasor. No trig calls in the sample loop.
  get(4,23);read(5,12);p.fpass(6,4);c(6,'*',32);f(6,6,'+',5);M.frac(p,6);save(12,6)
  for r,u,v in ((4,7,8),(5,10,13)):
   M.frac(p,r);p.fpass(6,r);M.interp(p,u,6,sine,255.999,256.)
   c(r,'+',.25);M.wrap1(p,r);M.interp(p,v,r,sine,255.999,256.)
 get(0,24);p.ifz(0,'NE',rotation)
 def osc2_table():
  # Interpolate two adjacent shapes into 95..127 once per block.
  get(5,12);c(5,'*',127);c(5,'+',.5);p.trunc(0,5)
  p.iconst(12,0);p.float_(5,0,12);p.fpass(4,5);c(4,'*',1/42);c(4,'+',.0001);c(4,'MIN',2)
  p.trunc(0,4);p.iconst(12,0);p.float_(4,0,12);c(4,'*',42);f(5,5,'-',4)
  p.iconst(12,2);p.if_(0,'EQ',12,lambda:c(5,'*',1/43),lambda:c(5,'*',1/42),kind='i')
  p.lsh(0,0,7);p.iconst(12,BANK+8704);p.iop(12,12,'+',0);p.seti(1,12)
  p.iconst(0,128);p.iop(12,12,'+',0);p.seti(2,12);ptr(4,addr(95))
  # Fade upper partials towards a sine on high notes.
  get(7,34);m(7,'*',33);p.fpass(6,7);c(6,'*',-10);c(6,'+',5);c(6,'MAX',0);c(6,'MIN',1);m(6,'*',14);c(7,'-',.03);c(7,'*',14);c(7,'MAX',0);c(7,'MIN',1)
  ptr(0,BANK+8704)
  def point():
   p.ldpost(0,1);p.ldpost(1,2);f(1,1,'-',0);f(1,1,'*',5);f(0,0,'+',1)
   p.ldpost(1,0);f(1,1,'-',0);f(1,1,'*',7);f(0,0,'+',1);f(0,0,'*',6);p.stpost(4,0)
  p.loop_r(9,32,point);get(0,95);put(127,0)
 get(0,13);p.ifz(0,'NE',osc2_table)
 get(4,17);c(4,'*',4);c(4,'MIN',1);put(22,4)
 get(4,17);f(4,4,'*',4);c(4,'*',10);c(4,'+',1);put(44,4)
 get(4,21);inv(4);f(4,4,'*',4);c(4,'+',.01);c(4,'MIN',1);put(45,4)
 # Precompute the negative branch scale and read the block gate once.
 get(14,19);c(14,'*',.9);c(14,'+',1);read(15,11)
 def folder():
  p.fpass(11,4);read(5,9);m(5,'*',20);f(4,4,'+',5)
  p.fconst(12,0);p.if_(4,'LT',12,lambda:f(4,4,'*',14))
  m(4,'*',44);m(4,'+',18)
  def tri():
   c(4,'*',.25);c(4,'+',.25);M.frac(p,4);c(4,'-',.5);absolute(4);c(4,'*',-4);c(4,'+',1)
  def sin():c(4,'*',.25);M.frac(p,4);M.interp(p,4,4,sine,255.999,256.)
  def wrap():c(4,'*',.5);c(4,'+',.5);M.frac(p,4);c(4,'*',2);c(4,'-',1)
  eq(16,0,tri,lambda:eq(16,1,sin,lambda:eq(16,2,wrap,lambda:(tri(),absolute(4),c(4,'*',2),c(4,'-',1)))))
  read(5,9);f(6,4,'-',5);m(6,'*',45);f(5,5,'+',6);save(9,5)
  f(4,4,'-',11);m(4,'*',22);f(4,4,'+',11)
 p.ld(0,C['buf']);p.seti(4,0)
 def sample():
  read(4,0);m(4,'+',32);M.wrap1(p,4);save(0,4)
  p.fpass(6,4);M.interp(p,4,4,addr(62),31.999,32.)
  def shift():
   # R1 still holds the interpolation fraction. Offset into Q from base.
   get(12,25);p.iconst(2,addr(62));p.iop(0,0,'-',2);p.iop(12,12,'+',0);p.seti(1,12)
   p.ldi(2,0,1);p.iconst(12,4);p.iop(0,12,'+',0);p.iconst(12,127);p.iop(0,0,'AND',12)
   get(12,25);p.iop(12,12,'+',0);p.seti(1,12);p.ldi(3,0,1)
   f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3)
   f(0,10,'*',8);f(1,13,'*',7);f(3,13,'*',8);f(5,10,'*',7)
   f(10,0,'+',1);f(13,3,'-',5)
   f(4,4,'*',13);f(2,2,'*',10);f(4,4,'-',2)
  get(12,24);p.ifz(12,'NE',shift)
  M.interp(p,5,6,sine,255.999,256.);m(5,'*',26);f(4,4,'+',5)
  read(5,55);m(5,'+',34);M.wrap1(p,5);save(55,5)
  def second():
   m(5,'*',33);M.frac(p,5);M.interp(p,5,5,addr(95),31.999,32.)
   f(5,5,'-',4);m(5,'*',13);f(4,4,'+',5)
  get(0,13);p.ifz(0,'NE',second)
  get(5,32);c(5,'*',.5);read(6,1);f(5,5,'+',6);M.wrap1(p,5);save(1,5)
  c(5,'-',.5);absolute(5);c(5,'*',-4);c(5,'+',1);m(5,'*',10);f(4,4,'+',5)
  read(0,2)
  for shift in (13,-17,5):p.lsh(1,0,shift);p.xor(0,0,1,12)
  save(2,0);p.iconst(12,-31);p.float_(5,0,12);m(5,'*',11);f(4,4,'+',5)
  get(0,17);p.ifz(0,'NE',folder)
  read(5,10);f(4,4,'-',5);c(4,'MIN',3);c(4,'MAX',-3)
  p.fpass(6,4);c(6,'*',.003);f(5,5,'+',6);save(10,5)
  c(4,'*',.54*trim);c(4,'MIN',.94);c(4,'MAX',-.94);p.ifz(15,'EQ',lambda:p.fconst(4,0));p.stpost(4,4)
 p.loop_r(9,32,sample)
