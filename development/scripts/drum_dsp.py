"""Independent drum voices."""
from dnfw.perc import program as P,machines as M
from op4_native import dsp
import west_layout as sc,drum_layout as dr
def render(p,L,kind):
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
 def yes(j,cb,no=None):get(0,j);test(0,'NE',0,cb,no)
 p.ld(9,C['t']);P.t146(p,10,9)
 import frame48, retrigger91
 retrigger91.prepare(p,L,8+kind)
 for j,slot in enumerate(dr.slots):
  frame48.fetch(p,slot);ic(4,'MIN',32512)
  p.iconst(12,-8);p.float_(4,4,12)
  if not j:c(4,'-',64)
  elif j==1:c(4,'*',3/127);c(4,'+',.5);p.trunc(4,4)
  else:c(4,'*',1/127)
  if not kind and j==1:
   # Preserve HW52 selector codes 42,85,127. Retired code 0 falls back to TOM.
   p.iconst(12,1);p.iop(4,4,'MAX',12);p.iop(4,4,'-',12)
  put(j,4)
 retrigger91.commit(p,L,dr.slots[:16])
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,a+512);p.iop(12,11,'+',12);p.seti(3,12)
 def fresh():
  p.iconst(4,0)
  for k in range(22 if kind==2 else 16):save(k,4)
  p.ld(4,C['t']);ic(4,'+',0x6ab42cd1);save(10,4)
  p.iconst(4,8+kind);M.vs(p,'on',4)
 M.v(p,0,'on');test(0,'NE',8+kind,fresh)
 def trigger():
  p.iconst(4,0)
  for k in [0,1,2,3,4,5,11,12,13]:save(k,4)
  p.fconst(4,1)
  for k in range(6,10):save(k,4)
  if kind==0:save(13,4);save(14,4)
  if kind==2:
   # Latch independent deviations for this strike without advancing the noise stream.
   from dnfw.perc import guard
   read(2,10);p.ld(1,guard.BLOCKS);p.iop(2,2,'XOR',1)
   get(4,12);f(4,4,'*',4);c(4,'*',.035)
   for i in range(7):
    for sh in (13,-17,5):p.lsh(1,2,sh);p.iop(2,2,'XOR',1)
    if i:
     p.iconst(12,-31);p.float_(0,2,12);f(0,0,'*',4);save(15+i,0)
  if kind==1:
   save(14,4);save(15,4)  # snap and second-mode envelopes
 p.ld(0,C['trig']);p.ifz(0,'NE',trigger)
 p.ld(0,C['buf']);p.seti(4,0)
 def silent():
  p.iconst(4,0);p.loop_r(9,32,lambda:p.stpost(4,4))
 def live():
  # Model-dependent root, second mode, decay scale and noise amount.
  presets=(
   [(112,1.18,.7,1),(215,1.31,.45,.65),(40,1.65,2,.25)],
   [(184,1.12,1,1),(346,1.34,.19,1.6),(475,1.82,.38,.24),(1370,1.46,.24,.09)],
   [(358,1,.48,1),(358,1,3,1),(251,1.23,5,1.2),(540,.96,1.5,.1)])[kind]
  get(0,1)
  for i,row in enumerate(presets):
   def setup():
    for k,v in enumerate(row):p.fconst(4,v);put(16+k,4)
   test(0,'EQ',i,setup)
  p.ld(4,C['lev']);m(4,'+',0);c(4,'-',60);c(4,'*',1/12);M.exp2(p,L,4,4)
  m(4,'*',16);c(4,'*',1/48000);c(4,'MIN',.042 if kind==2 else .18);put(16,4)
  get(4,6);c(4,'*',1.45);c(4,'+',.75);m(4,'*',17);put(17,4)
  get(4,8);m(4,'*',19);c(4,'*',1.65);put(8,4)
  get(4,3);f(4,4,'*',4);c(4,'*',6);put(3,4)
  if kind==1:
   # SPRD: 6..21.3 ms inter-strike time. DAMP: independent CLAV mode attenuation.
   get(4,5);c(4,'*',-119);c(4,'+',166);c(4,'*',1/48000);put(26,4)
   get(4,5);f(4,4,'*',4);c(4,'*',-.009);c(4,'+',1);put(27,4)
   get(4,14);c(4,'*',1.25);put(14,4)
   get(4,5);c(4,'*',.68);put(28,4)
  for j,rate,span in ((2,.012,8),(4,.055,6),(9,.023,8),(13,.11,5)):
   if kind==2 and j==13:continue
   get(4,j);c(4,'*',-span)
   if j==2 or (j==9 and kind==2):
    # Approximate inverse decay scaling with model offsets.
    get(0,1)
    for i,(_,_,v,_) in enumerate(presets):
     import math
     test(0,'EQ',i,lambda:c(4,'+',-math.log2(v)))
   M.exp2(p,L,4,4);c(4,'*',-rate);c(4,'+',1);put(j,4)
  for j in (10,11):
   get(4,j);f(4,4,'*',4);c(4,'*',.99 if j==10 else .72);c(4,'+',.005);put(j,4)
  if kind==0:
   # TOM and CONG: independent damping for the second mode. SUB: morph and sub level.
   get(0,1);get(4,14);f(2,4,'*',4)
   def tom():
    c(2,'*',-.006);c(2,'+',1);put(26,2)
    c(2,'*',.9994);put(27,2)
    get(4,5);c(4,'*',.62);put(28,4)
   def conga():
    p.fpass(1,2);c(1,'*',-.005);c(1,'+',1);m(1,'*',2);put(2,1)
    c(2,'*',-.009);c(2,'+',1);put(26,2)
    p.fconst(1,.995);put(27,1)
    get(4,5);c(4,'*',.44);put(28,4)
   def sub_bass():
    get(4,5);c(4,'*',127/64);c(4,'MIN',1);put(28,4)
    get(4,5);c(4,'*',127/63);c(4,'-',64/63);c(4,'MAX',0)
    p.fpass(2,4);c(2,'*',.26);p.fconst(12,1);f(2,12,'-',2);put(29,2)
    f(4,4,'*',4);c(4,'*',38);c(4,'+',1);put(30,4)
    get(4,14);c(4,'*',.8);put(31,4)
    p.fconst(4,1);put(26,4);put(27,4)
   test(0,'EQ',0,tom);test(0,'EQ',1,conga);test(0,'EQ',2,sub_bass)
  if kind==2:
   for j,x in enumerate((1,1.49,2.073,2.819,3.713,4.217)):
    get(4,5);c(4,'*',x-1);c(4,'+',1 if j<2 else x*.45+.55)
    if j%2:m(4,'*',17)
    # INHM bends individual modes in alternating directions. Keep the root.
    read(2,16+j)
    if j:
     get(1,14);c(1,'*',(0,.29,-.18,.13,-.24,.19)[j]);f(2,2,'+',1)
    c(2,'+',1);f(4,4,'*',2);put(20+j,4)
   # R7 is the fast contact or upper bank envelope. R6 is independent noise.
   get(0,1);get(4,13);f(2,4,'*',4)
   p.fconst(1,0);put(26,1);put(27,1)
   def choke():
    p.fpass(1,2);c(1,'*',-.012);c(1,'+',1)
    for k in (2,9):
     get(3,k);f(3,3,'*',1);put(k,3)
    p.fpass(1,4);c(1,'*',1.45);put(27,1)
    p.fconst(1,.991);put(13,1)
   def damp_open():
    p.fpass(1,2);c(1,'*',-.004);c(1,'+',1);put(13,1)
   def bloom():
    p.fpass(1,4);c(1,'*',-.98);put(26,1)
    p.fconst(1,1);f(1,1,'-',4);f(1,1,'*',1);c(1,'*',-.011);c(1,'+',.99972);put(13,1)
   test(0,'EQ',0,choke);test(0,'EQ',1,damp_open);test(0,'EQ',2,bloom)
   test(0,'EQ',3,lambda:put(28,4))
  for r,k in [(4,6),(5,7),(6,8),(7,9),(8,10),(10,11),(11,12),(13,13)]:read(r,k)
  def sample(model=None):
   for sh in (13,-17,5):p.lsh(1,8,sh);p.iop(8,8,'XOR',1)
   p.iconst(12,-31);p.float_(15,8,12)
   p.fpass(14,5)
   m(14,'*',3)
   c(14,'+',1);m(14,'*',16)
   def phase(j):
    read(0,j);c(1,'MIN',.474);f(0,0,'+',1);M.wrap1(p,0);save(j,0)
   if kind!=2:
    def oscillator(j):
     p.fpass(1,14)
     if j==1:m(1,'*',17)
     if j==2:c(1,'*',2.71 if kind else 2.43)
     if j==3:c(1,'*',.5)
     phase(j)
     if kind==0 and j==0:
      def slap():
       # R3 holds the second mode. Wrap only the read phase.
       f(1,3,'*',13);m(1,'*',28);f(0,0,'+',1)
       p.iconst(12,0);p.if_(0,'LT',12,lambda:c(0,'+',1));M.wrap1(p,0)
      if model==1:slap()
     c(0,'*',128);c(0,'MIN',127.99998);p.trunc(1,0);p.iconst(12,0);p.float_(2,1,12)
     f(0,0,'-',2);p.lsh(1,1,2);ic(1,'+',sc.BANK);p.seti(1,1)
     p.ldi(1,0,1);p.ldi(2,1,1);f(2,2,'-',1);f(2,2,'*',0);f(0,1,'+',2)
     if kind==1 and not j:p.fpass(3,0)
    if kind==0:
     oscillator(1);p.fpass(3,0);oscillator(0)
     def shape():
      # Triangle with the same zero crossings as sine, then saturate its flanks.
      read(1,0);c(1,'-',.5);ic(1,'AND',0x7fffffff);c(1,'-',.25)
      ic(1,'AND',0x7fffffff);c(1,'*',-4);c(1,'+',1)
      read(2,0);c(2,'-',.5);p.iconst(12,0);p.if_(2,'GE',12,lambda:c(1,'*',-1))
      m(1,'*',30);c(1,'MIN',1);c(1,'MAX',-1);m(1,'*',29)
      f(1,1,'-',0);m(1,'*',28);f(0,0,'+',1)
     if model==2:shape()
     if model!=2:read(1,14);f(3,3,'*',1);m(1,'*',26);save(14,1)
     m(3,'*',7);f(3,0,'+',3)
     def add_ring():
      oscillator(2);m(0,'*',28);f(0,0,'*',13);f(3,3,'+',0)
     def add_sub():
      oscillator(3);m(0,'*',31);f(3,3,'+',0)
     if model==0:add_ring()
     if model==2:add_sub()
     else:m(13,'*',27)
    if kind==1:
     oscillator(0);oscillator(1)
     def damp():
      read(1,15);f(0,0,'*',1);m(1,'*',27);save(15,1)
     get(1,1);test(1,'EQ',3,damp)
     m(0,'*',7);f(3,3,'+',0)
     def ring():
      oscillator(2);m(0,'*',28);f(3,3,'+',0)
     get(1,1);test(1,'EQ',2,ring)
    f(3,3,'*',4)
   else:
    def square(j):
     p.fpass(1,14);m(1,'*',20+j);phase(j)
     c(0,'-',.5);ic(0,'AND',0x80000000);ic(0,'OR',0x3f800000)
    square(0);p.fpass(3,0);square(1)
    def bell():
     f(2,3,'*',0);c(2,'*',1.41421356);f(3,3,'+',0)
     f(2,2,'-',3);m(2,'*',28);f(3,3,'+',2)
    def cymbals():
     f(3,3,'+',0)
     for j in range(2,6):
      square(j)
      if j==2:p.fpass(2,0)
      else:f(2,2,'+',0)
     get(1,1)
     def swell():
      p.fpass(1,7);m(1,'*',26);c(1,'+',1);f(2,2,'*',1)
     test(1,'EQ',1,lambda:f(2,2,'*',7),swell)
     f(3,3,'+',2)
    get(1,1);test(1,'EQ',3,bell,cymbals)
    c(3,'*',.47);m(3,'*',7);f(3,3,'*',4)
   f(0,15,'*',6);m(0,'*',8)
   if kind==1:
    # SNR wire coupling follows membrane energy. SNAP decays with tau ~3.5 ms.
    def wire():
     f(1,3,'*',3);c(1,'MIN',1);c(1,'-',.38);m(1,'*',5);c(1,'*',1.8);c(1,'+',1);f(0,0,'*',1)
    get(1,1);test(1,'EQ',0,wire)
    read(1,14);f(2,0,'*',1);m(2,'*',14);f(0,0,'+',2);c(1,'*',.994);save(14,1)
    def clap():
     # Three separated strikes, then diffuse noise tail.
     m(13,'+',26);p.fconst(12,3)
     def pulses():
      p.trunc(1,13);fl(1);f(1,13,'-',1);c(1,'*',-2);c(1,'+',1);c(1,'MAX',.025);f(0,0,'*',1)
     p.if_(13,'LT',12,pulses)
    get(1,1);test(1,'EQ',1,clap)
   if kind==2:
    f(1,0,'*',7);m(1,'*',27);f(0,0,'+',1);f(0,0,'+',3)
   f(1,0,'-',10);m(1,'*',10);f(10,10,'+',1)
   f(0,10,'-',11);m(0,'*',11);f(11,11,'+',0);f(0,10,'-',11)
   if kind!=2:f(0,0,'+',3)
   if kind!=2:
    f(1,15,'*',7)
    m(1,'*',12);f(0,0,'+',1)
   c(0,'MAX',-1.3);c(0,'MIN',1.3)
   f(1,0,'*',0);f(1,1,'*',0);c(1,'*',.195);f(0,0,'-',1);m(0,'*',15)
   c(0,'*',(.73,.79,.96)[kind]);p.stpost(4,0)
   for r,j in ((4,2),(5,4),(6,9),(7,13)):m(r,'*',j)
  if kind==0:
   # Decode TYPE once per block. Model-specific work is omitted from the other loops.
   def block(t):p.loop_r(9,32,lambda:sample(t))
   get(0,1);test(0,'EQ',0,lambda:block(0),lambda:test(0,'EQ',1,lambda:block(1),lambda:block(2)))
  else:p.loop_r(9,32,sample)
  for r,k in [(4,6),(5,7),(6,8),(7,9),(8,10),(10,11),(11,12),(13,13)]:save(k,r)
 read(0,6);read(1,8);f(0,0,'+',1);read(1,9);f(0,0,'+',1)
 p.fconst(12,.00001);p.if_(0,'LT',12,silent,live)
 p.ld(0,C['sbase']);p.seti(2,0)
