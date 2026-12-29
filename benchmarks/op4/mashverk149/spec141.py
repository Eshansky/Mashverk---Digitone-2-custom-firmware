from loc115 import *
import drum_layout as dr,frame48,west_layout as wv
from dnfw.perc import machines as M,program as P,live
VEC=0x200e4000
SPEC=0x200e6000
SCR=0x2e5260
FX=0x200a8000
assert bs.read_span(data,wv.BANK,len(wv.bank))==wv.bank
def engine(vector):
 name='vect' if vector else 'spect'
 g=z.start(name)
 C=(L:=live.layout(sin=ft.SINE)).C;L.T['exp2']=ft.EXP
 f=g.fop;i=g.iop;c=g.iconst;fc=g.fconst
 def cn(r,op,v):
  fc(12,v);f(r,r,op,12)
 def mem(r,op,k):
  g.ld(12,SCR+4*k);f(r,r,op,12)
 def get(r,k):g.ld(r,SCR+4*k)
 def put(k,r):g.st(SCR+4*k,r)
 if vector:
  # Entry replaces the comparison against TWIN. Old IDs follow unchanged branches.
  c(12,11);g.e('COMP(R0,R12);');g.jump_abs('LT',0xbe12c2,'legacy');g.jump_abs('EQ',0xbdc000,'twin')
  c(12,13);g.e('COMP(R0,R12);');g.jump_abs('EQ',sw(SPEC),'spectral')
 g.ld(9,C['t']);P.t146(g,10,9);frame48.prepare(g)
 for k,s in enumerate(dr.slots[:16]):
  frame48.fetch(g,s);c(12,32512);i(4,4,'MIN',12)
  if k:g.lsh(4,4,-8)
  c(12,0 if k else -8);g.float_(4,4,12)
  if k==0:cn(4,'-',64)
  elif vector and 8<=k<=11:
   cn(4,'*',48/127);cn(4,'+',.5);g.trunc(4,4);c(12,0);g.float_(4,4,12);cn(4,'-',24)
  elif vector and 4<=k<=7:pass
  elif not vector and k in (4,5):
   cn(4,'-',64);cn(4,'*',1/64)
  else:cn(4,'*',1/127)
  put(k,4)
 # Shift only the overtones. A centred control is exactly neutral.
 if not vector:
  for n,sl in enumerate((25,64)):
   frame48.fetch(g,sl);c(12,32512);i(4,4,'MIN',12)
   c(12,-8);g.float_(4,4,12)
   if n==0:
    cn(4,'-',64);fc(12,0);g.if_(4,'GT',12,lambda:cn(4,'*',64/63))
    cn(4,'*',1/128)
   else:
    cn(4,'*',1/127);fc(12,1);f(4,12,'-',4)
   put(17+n,4)
 g.ld(0,C['sbase']);g.seti(2,0)
 M.v(g,0,'on');c(12,1151 if vector else 1152)
 def reset():
  M.vs(g,'on',12);c(4,0)
  for j in range(14,30):g.sti(j,2,4)
 g.if_(0,'NE',12,reset,kind='i')
 # Free-running phases on retriggers, weighted gains interpolated across 32 samples.
 g.ld(4,C['lev']);mem(4,'+',0);cn(4,'-',69);cn(4,'*',1/12);put(16,4)
 if not vector:
  M.exp2(g,L,4,4);cn(4,'*',440/48000);put(16,4)
  # Center spans partials 1..8. Width is the inverse bandwidth of the triangular window.
  get(4,1);cn(4,'*',7);put(1,4)
  get(4,2);fc(12,1);f(4,12,'-',4);f(4,4,'*',4);cn(4,'*',1.4);cn(4,'+',.12);put(2,4)
 for k in range(4 if vector else 8):
  if vector:
   get(4,3);cn(4,'*',[-.17,.08,-.08,.17][k]);mem(4,'+',8+k);cn(4,'*',1/12);mem(4,'+',16);M.exp2(g,L,4,4);cn(4,'*',440/48000)
   get(5,1);get(6,2);fc(12,1.)
   if not k&1:f(5,12,'-',5)
   if not k&2:f(6,12,'-',6)
   f(5,5,'*',6);mem(5,'*',12+k);cn(5,'*',.52)
   # Morph at exact 0,42,84,127. 5 band-limited banks shared with WEST.
   get(13,4+k);c(10,wv.BANK)
   for h in (16,8,4,2):
    fc(12,.39/h);g.if_(4,'GT',12,lambda:(c(12,2064),i(10,10,'+',12)))
   def shift():
    cn(13,'-',42);c(12,516);i(10,10,'+',12)
   fc(12,42);g.if_(13,'GE',12,shift)
   fc(12,42);g.if_(13,'GE',12,lambda:(shift(),cn(13,'*',42/43)))
   cn(13,'*',1/42)
  else:
   get(4,6);cn(4,'*',.008*k*k);cn(4,'+',1);cn(4,'*',k+1)
   if k:mem(4,'+',17)
   mem(4,'*',16)
   get(5,1);cn(5,'-',k);g.e('F5 = ABS F5;');mem(5,'*',2);cn(5,'MIN',1);mem(5,'*',3)
   fc(12,1);f(5,12,'-',5);mem(5,'*',8+k);mem(5,'*',7)
   # Negative balance isolates even partials. Positive isolates odd.
   get(6,4);cn(6,'*',1 if not k&1 else -1);cn(6,'MIN',0);cn(6,'+',1);f(5,5,'*',6)
   get(6,5);cn(6,'*',(k-3.5)/4);cn(6,'+',1);f(5,5,'*',6);cn(5,'*',.36)
   if (k+1)%3==0:mem(5,'*',18)
   c(10,ft.SINE)
  # Smoothly remove components in the final 3.4 kHz instead of folding above Nyquist.
  fc(12,.48);f(6,12,'-',4);cn(6,'*',1/.07);cn(6,'MAX',0);cn(6,'MIN',1);f(5,5,'*',6)
  cn(4,'MIN',.48);cn(4,'*',2**32);g.trunc(9,4)
  g.ldi(8,14+k,2);g.ldi(14,22+k,2);g.sti(22+k,2,5)
  f(15,5,'-',14);cn(15,'*',1/32)
  # The accumulator is live only from the first to the last partial of this voice.
  last=k==(3 if vector else 7)
  silent,done=g.label('zero'),g.label('done')
  # Skip only if the previous and target amplitudes are both +0. No threshold.
  # LSHIFT and addition give the original 32 modulo-2^32 phase advances.
  if k and not last:
   render=g.label('active')
   i(0,14,'OR',5);g.jump('NE',render)
   # Adding +0 to -0 changes its sign. Keep the original path if any
   # prefix sum is exactly -0 (0x80000000, the minimum signed integer).
   c(0,0x2e5300);g.seti(1,0);c(1,0);c(0,0)
   g.e(f'LCNTR = 8, DO {name}check{k} UNTIL LCE;')
   for step in range(4):
    if step==3:g.raw(f'{name}check{k}:')
    g.e('R1 = MIN(R1, R0), R0 = DM(I1, M6);')
   i(1,1,'MIN',0);c(0,0x80000000)
   g.e('COMP(R1, R0);');g.jump('NE',silent)
   g.place(render)
  c(0,0x2e5300);g.seti(4,0)
  if last:g.ld(0,C['buf']);g.seti(3,0)
  bits=25 if vector else 24
  c(12,-bits)
  def partial(mode):
   label=f'{name}end{k}_{mode}'
   if mode=='sin128':c(10,ft.SINE)
   g.e(f'LCNTR = 32, DO {label} UNTIL LCE;')
   g.lsh(0,8,-bits);g.lsh(0,0,3 if mode=='sin128' else 2)
   i(3,10,'+',0)
   g.e('F14 = F14 + F15, I1 = R3;')
   g.e(f'R1 = FEXT R8 BY 0:{bits};')
   g.e('F1 = FLOAT R1 BY R12, R2 = DM(0, I1);')
   g.e('R8 = R8 + R9, R3 = DM(%d, I1);'%(2 if mode=='sin128' else 1))
   f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3)
   if mode=='morph':
    g.ldi(5,129,1);g.ldi(3,130,1)
    f(3,3,'-',5);f(3,3,'*',1);f(5,5,'+',3)
    f(5,5,'-',2);f(5,5,'*',13);f(2,2,'+',5)
   if k:
    g.e('F2 = F2 * F14, R6 = DM(%s);'%('I4, M6' if last else '0, I4'))
    f(2,2,'+',6)
   else:f(2,2,'*',14)
   g.raw(label+':');g.stpost(3 if last else 4,2)
  if vector:
   # At exact morph points the high table has zero weight. At the
   # upper endpoint (127) retain the original subtraction and addition.
   morph,single=g.label('morph'),g.label('single')
   g.ipass(13,13);g.jump('NE',morph)
   # Every band's sine has the same values and slopes as even L1 indices.
   get(0,4+k);g.ipass(0,0);g.jump('NE',single)
   partial('sin128');g.jump('',done)
   g.place(single);partial('single');g.jump('',done)
   g.place(morph);partial('morph')
  else:partial('sin256')
  if k and not last:
   g.jump('',done);g.place(silent);g.lsh(0,9,5);i(8,8,'+',0)
  g.place(done);g.sti(14+k,2,8)
 g.jump_abs('',0xbe12bf,'normal output')
 return asm(g,name,VEC if vector else SPEC)
def pad(blob):return blob+bytes(-len(blob)%32)
