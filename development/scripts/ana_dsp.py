"""ANA type 10. 101 oscillator, fractional mono delay."""
import math
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import ana_layout as ch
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
 def eq(k,x,fn):get(0,k);test(0,'EQ',x,fn)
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
 for n,slot in enumerate(ch.slots):
  j=ch.legacy[n]
  P.half(p,4,M.frame_offset(slot),10)
  if j==1:
   ic(4,'MIN',127<<8);p.iconst(12,-8);p.float_(4,4,12);put(j,4);continue
  p.lsh(4,4,-8);ic(4,'MIN',ch.span[n])
  if j not in (0,12,22,28):
   fl(4)
   if ch.top[n]!=127:
    c(4,'*',ch.top[n]/ch.span[n]);c(4,'+',.5);p.trunc(4,4)
  put(j,4)
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12)
 p.lsh(4,9,11);ic(4,'+',dsp.MD_DELAY_DDR);put(32,4)
 def fresh():
  p.iconst(4,0)
  for k in range(34):save(k,4)
  for k,x in [(2,0x2359751),(14,0x59de1b)]:
   p.iconst(12,x);p.iop(4,12,'+',9);save(k,4)
  p.iconst(4,6);M.vs(p,'on',4)
  p.ld(4,C['lev']);save(11,4)
 M.v(p,0,'on');test(0,'NE',6,fresh)
 # Reset the oscillator on a strike. AMP and note release belong to the stock voice.
 def strike():
  p.iconst(4,0)
  for k in (13,17,18):save(k,4)
  save(0,4);save(1,4);save(12,4)
  for k in (21,22,23,24,26):save(k,4)
  p.fconst(4,1);save(25,4)
  read(4,20);p.ifz(4,'EQ',lambda:(p.ld(4,C['lev']),save(11,4)))
  p.iconst(4,1);save(20,4)
 p.ld(0,C['trig']);p.ifz(0,'NE',strike)
 # Modulation and glide at the audio block rate (1500 Hz).
 timing(4,22);c(4,'*',3);c(4,'MIN',1);eq(22,0,lambda:p.fconst(4,1))
 read(5,11);p.ld(6,C['lev']);f(6,6,'-',5);f(6,6,'*',4);f(5,5,'+',6);save(11,5)
 get(4,24);exp(4,.05/1500,30/1500);read(5,12);f(4,4,'+',5)
 p.fconst(12,1);p.if_(4,'GE',12,lambda:(c(4,'-',1),random(14)));save(12,4)
 eq(25,0,lambda:tri(4));eq(25,1,lambda:M.sin_(p,L,4,4))
 def square():
  p.fconst(12,.5);p.if_(4,'LT',12,lambda:p.fconst(4,1),lambda:p.fconst(4,-1))
 eq(25,2,square);eq(25,3,lambda:(read(4,14),p.iconst(12,-31),p.float_(4,4,12)))
 timing(5,28);read(6,13);f(6,6,'+',5);c(6,'MIN',1);eq(28,0,lambda:p.fconst(6,1));save(13,6);f(4,4,'*',6);put(34,4)
 read(4,15);p.ld(5,C['t']);fl(5);c(5,'*',.000011);c(5,'+',.00019);f(4,4,'+',5);M.wrap1(p,4);save(15,4);M.sin_(p,L,4,4)
 m(4,'*',29);c(4,'*',.22/127)
 read(5,11);f(4,4,'+',5);m(4,'+',1);c(4,'-',64)
 get(5,27);c(5,'*',2/127);m(5,'*',34);f(4,4,'+',5)
 c(4,'-',69);c(4,'*',1/12);M.exp2(p,L,4,4);c(4,'*',440/48000);c(4,'MIN',.46);put(35,4)
 M.recip(p,5,4);put(36,5)
 get(4,3);c(4,'*',.5/127)
 get(5,26);c(5,'*',.42/127);m(5,'*',34);f(4,4,'+',5)
 c(4,'MAX',.5/127);c(4,'MIN',1-.5/127);put(37,4);c(4,'*',-2);put(38,4)
 for j in range(4):
  get(4,4+j);c(4,'*',[.56,.36,.33,.32][j]/127)
  if j==0:c(4,'*',1.18)
  if j==1:eq(3,0,lambda:p.fconst(4,0))
  if j==2:c(4,'*',1.28)
  put(39+j,4)
 # Mono chorus tap. The cursor and delay length are always bounded within one slot.
 p.fconst(4,.48/1500);eq(30,2,lambda:p.fconst(4,.83/1500));eq(30,3,lambda:p.fconst(4,1.36/1500))
 read(5,16);f(4,4,'+',5);M.wrap1(p,4);save(16,4);tri(4)
 c(4,'*',78);eq(30,3,lambda:c(4,'*',.64));c(4,'+',298)
 read(5,18);p.ifz(5,'EQ',lambda:save(19,4));read(5,19);f(4,4,'-',5);c(4,'*',1/32);put(51,4)
 p.fconst(4,44/127);put(52,4)
 p.ld(0,C['buf']);p.seti(4,0)
 def chorus():
  read(8,17);ic(8,'AND',511);p.lsh(0,8,2);get(12,32);p.iop(0,12,'+',0);p.seti(1,0);p.sti(0,1,10)
  read(5,19);m(5,'+',51);c(5,'MAX',2);c(5,'MIN',510);save(19,5)
  p.trunc(6,5);p.iop(8,8,'-',6);ic(8,'AND',511)
  p.iconst(12,0);p.float_(6,6,12);f(5,5,'-',6)
  read(7,18);ic(7,'+',1);ic(7,'MIN',512);save(18,7)
  def wet():
   for j in (0,1):
    if j:ic(8,'+',-1);ic(8,'AND',511)
    p.lsh(0,8,2);get(12,32);p.iop(0,12,'+',0);p.seti(1,0);p.ldi(6+j,0,1)
   f(7,7,'-',6);f(7,7,'*',5);f(6,6,'+',7)
   read(7,18);fl(7);c(7,'-',384);c(7,'*',1/128);m(7,'*',52)
   f(6,6,'-',10);f(6,6,'*',7);f(10,10,'+',6)
  test(7,'GT',384,wet)
  read(8,17);ic(8,'+',1);ic(8,'AND',511);save(17,8)
 # Page 3. Keep the original inner loop intact for a neutral patch.
 def inv(r):p.fconst(12,1);f(r,12,'-',r)
 def ab(r):p.iconst(12,0x7fffffff);p.iop(r,r,'AND',12)
 def active_setup():
  # Four linearly interpolated regions, including an inverse saw at 127.
  get(4,8);c(4,'*',1/32);p.fpass(5,4);c(5,'-',3);c(5,'MAX',0);c(5,'*',32/31);c(4,'MIN',3);f(4,4,'+',5)
  for n in range(5):
   p.fpass(5,4);c(5,'-',n);ab(5);inv(5);c(5,'MAX',0);put(60+n,5)
  get(5,60);m(5,'+',61);m(5,'-',64);put(60,5)
  get(5,61);c(5,'*',.84);put(61,5)
  # Crossfade only when both mixer inputs are present.
  get(5,9);c(5,'*',1/127);get(6,39);m(6,'MIN',40);c(6,'*',4);c(6,'MIN',1);f(5,5,'*',6);put(65,5)
  get(5,10);c(5,'*',.34/127);put(66,5)
  get(5,11);c(5,'*',.12/127);put(67,5)
  get(5,13);c(5,'*',6/127);c(5,'+',1);put(68,5)
  get(5,14);c(5,'-',64);put(69,5)
  get(5,16);c(5,'*',1.45/127);put(70,5)
  get(5,8)
  for k in (9,10,11,13):m(5,'+',k)
  put(76,5)
  # Coefficients of a continuous noise tint between five anchor spectra.
  get(4,14);c(4,'*',1/32);p.fpass(5,4);c(5,'-',3);c(5,'MAX',0);c(5,'*',32/31);c(4,'MIN',3);f(4,4,'+',5)
  for n in range(5):
   p.fpass(5,4);c(5,'-',n);ab(5);inv(5);c(5,'MAX',0);put(71+n,5)
  get(4,71);c(4,'*',8);get(5,72);c(5,'*',3);f(4,4,'+',5);put(71,4)
  get(4,72);c(4,'*',1.1);put(72,4)
  get(4,73)
  for k,x in [(72,.27),(74,.90),(75,.70)]:
   get(5,k);c(5,'*',x);f(4,4,'+',5)
  put(73,4)
  get(4,74);c(4,'*',-.4);m(4,'-',75);get(5,75);c(5,'*',.3);f(4,4,'+',5);put(74,4)
 def run_if(k,cb):
  get(0,k);p.ifz(0,'NE',cb)
 def sample(mod):
  # Saw and pulse share the same phase, with polynomial corrections at each edge.
  read(4,0);get(6,35);get(8,38);get(5,37)
  if mod:
   p.fpass(13,4)
   def subfm():
    # Integral of the actual divider square, centered over its period.
    read(0,1);get(1,15);p.ifz(1,'EQ',lambda:ic(0,'AND',1))
    fl(0);f(0,0,'+',4)
    def symmetric():
     get(1,15);p.ifz(1,'NE',lambda:c(0,'*',.5))
     c(0,'-',1);ab(0);c(0,'-',.5)
    def narrow():
     p.fconst(12,1);p.if_(0,'GT',12,lambda:(c(0,'-',4),c(0,'*',-1/3)));c(0,'-',.5)
    get(1,15);test(1,'EQ',2,narrow,symmetric)
    m(0,'*',66);f(4,4,'+',0)
   run_if(10,subfm)
   def feedback():
    read(0,21);m(0,'*',67);f(4,4,'+',0)
   run_if(11,feedback)
   p.fconst(12,0);p.if_(4,'LT',12,lambda:c(4,'+',1));M.wrap1(p,4)
  p.if_(4,'LT',5,lambda:c(8,'+',2))
  p.fpass(10,4);c(10,'*',2);c(10,'-',1)
  def edge(op):
   p.fpass(7,5);p.fconst(12,.5);p.if_(7,'GT',12,lambda:c(7,'-',1))
   p.iconst(12,0x7fffffff);p.iop(11,7,'AND',12)
   def correct():
    m(11,'*',36);c(11,'-',1);f(11,11,'*',11)
    p.fconst(12,0);p.if_(7,'GE',12,lambda:c(11,'*',-1))
    f(8,8,op,11)
    if op=='+':f(10,10,'-',11)
   p.if_(11,'LT',6,correct)
  f(5,4,'-',5);p.fconst(12,0);p.if_(5,'LT',12,lambda:c(5,'+',1));edge('-')
  p.fpass(5,4);edge('+')
  if mod:
   def shape():
    f(0,10,'*',10);c(0,'-',1/3);m(0,'*',61);m(10,'*',60);f(10,10,'-',0)
    p.fpass(1,4);tri(1);m(1,'*',62);f(10,10,'+',1)
    p.fpass(1,4);c(1,'*',8);c(1,'-',1);p.fpass(2,4);c(2,'*',-8/3);c(2,'+',5/3)
    f(1,1,'MIN',2);m(1,'*',63);f(10,10,'+',1)
   run_if(8,shape)
   p.fpass(4,13)
  m(10,'*',39);m(8,'*',40)
  if mod:
   def cross():
    f(0,10,'*',8);c(0,'*',-2.8);f(1,10,'-',8);f(0,0,'-',1);m(0,'*',65);f(10,1,'+',0)
   get(0,9);p.ifz(0,'NE',cross,lambda:f(10,10,'-',8))
   p.fpass(0,10);c(0,'MIN',1);c(0,'MAX',-1);save(21,0)
  else:f(10,10,'-',8)
  read(5,1);get(0,15);p.ifz(0,'EQ',lambda:ic(5,'AND',1))
  eq(15,1,lambda:p.lsh(5,5,-1))
  p.fconst(7,-1);p.ifz(5,'EQ',lambda:p.fconst(7,1));eq(15,2,lambda:c(7,'+',.5))
  m(7,'*',41);f(10,10,'+',7)
  def wrap():
   c(4,'-',1);read(5,1);ic(5,'+',1);ic(5,'AND',3);save(1,5)
  f(4,4,'+',6);p.fconst(12,1);p.if_(4,'GE',12,wrap);save(0,4)
  random(2);p.iconst(12,-31);p.float_(4,0,12)
  if mod:
   def color():
    read(0,22);read(1,23);read(2,24);save(24,4)
    f(3,4,'-',0);c(3,'*',.022);f(0,0,'+',3);save(22,0)
    f(3,4,'-',1);c(3,'*',.24);f(1,1,'+',3);save(23,1)
    m(0,'*',71);m(1,'*',72);m(2,'*',74);m(4,'*',73)
    for k in (0,1,2):f(4,4,'+',k)
   run_if(69,color)
  m(4,'*',42);f(10,10,'+',4)
  if mod:
   def punch():
    read(0,25);m(0,'*',70);c(0,'+',1);f(10,10,'*',0)
   run_if(16,punch)
   def fold():
    m(10,'*',68);c(10,'*',.46);c(10,'+',33)
    p.fpass(0,10);c(0,'*',.25);p.trunc(0,0);fl(0);c(0,'*',4)
    f(10,10,'-',0);c(10,'-',2);ab(10);inv(10);c(10,'*',1/.46)
   run_if(13,fold)
  c(10,'*',.46);c(10,'MIN',.94);c(10,'MAX',-.94)
  if mod:
   # Remove offset from asymmetric oscillator processing before the chorus.
   def dc_block():
    read(0,26);f(10,10,'-',0);p.fconst(12,.0013);f(1,10,'*',12);f(0,0,'+',1);save(26,0)
    c(10,'MIN',.94);c(10,'MAX',-.94)
   get(0,76);p.ifz(0,'NE',dc_block,lambda:save(26,0))
  get(0,30);p.ifz(0,'NE',chorus,lambda:(p.iconst(4,0),save(18,4)))
  read(0,20);p.ifz(0,'EQ',lambda:p.fconst(10,0));p.stpost(4,10)
 # Decay the one-shot on every block, even with no punch dialled in.
 def extended():
  active_setup()
  p.loop_r(9,32,lambda:sample(True))
 def neutral():
  p.iconst(0,0);save(21,0);save(26,0)
  p.loop_r(9,32,lambda:sample(False))
 get(4,14);c(4,'-',64);ab(4)
 for k in (8,9,10,11,13,16):m(4,'+',k)
 p.ifz(4,'NE',extended,neutral)
 read(4,25);c(4,'*',.94);save(25,4)
