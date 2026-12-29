from kernel import *
from settings135 import *
from dnfw.perc import costs
import drum_layout as dr,hashlib
STRING=0x200ec000
LOGIC=0x200e7c20
RING=0x200ee000
ENTRY=0x200e7c00
# Private to a single serial synth call. Same temporary L1 windows as VECTOR.
SCR=0x2e5260
TMP=0x2e5300
# The old WAVE L1 allocation was retired before HW142. Its first 132 bytes
# are part of a different boot block and are deliberately left alone.
LUT=0x2e1100
DIV=LUT+80
def tables():
 waves=[wv.bank[i:i+516] for i in range(0,len(wv.bank),516)]
 unique=list(dict.fromkeys(waves))
 assert len(waves)==20 and len(unique)==11
 ptr=[LUT+112+516*unique.index(w) for w in waves]
 blob=struct.pack('<20I8f',*ptr,*[1/d for d in range(1,9)])+b''.join(unique)
 for addr,w in zip(ptr,waves):assert blob[addr-LUT:addr-LUT+516]==w
 return blob+bytes(-len(blob)%32)
def engine(logic):
 name='logic143' if logic else 'string143'
 g=z.start(name)
 L=live.layout(sin=ft.SINE);C=L.C;L.T['exp2']=ft.EXP
 c=g.iconst;f=g.fop;i=g.iop;fc=g.fconst
 def cn(r,op,x):
  fc(12,x);f(r,r,op,12)
 def get(r,k):g.ld(r,SCR+4*k)
 def put(k,r):g.st(SCR+4*k,r)
 def buf(idx):
  g.ld(0,C['buf']);g.seti(idx,0)
 def begin(label):g.e(f'LCNTR = 32, DO {name}{label} UNTIL LCE;')
 def end(label):g.raw(name+label+':')
 def ramp(reg,delta,target,j):
  g.ldi(reg,j,2);f(delta,target,'-',reg);cn(delta,'*',1/32);g.sti(j,2,target)
 g.ld(9,C['t']);P.t146(g,10,9);frame48.prepare(g)
 for j,s in enumerate(dr.slots[:8]):
  frame48.fetch(g,s);c(12,32512);i(4,4,'MIN',12)
  if logic and j in range(1,7):
   g.lsh(4,4,-(12 if j in (1,2,6) else 13))
  else:
   c(12,-8);g.float_(4,4,12)
   if j:cn(4,'*',1/127)
   else:cn(4,'-',64)
  put(j,4)
 g.ld(0,C['sbase']);g.seti(2,0)
 M.v(g,0,'on');c(12,1421 if logic else 1420)
 def reset():
  M.vs(g,'on',12);c(4,0)
  for j in range(14,30):g.sti(j,2,4)
  if logic:
   fc(4,127.5);g.sti(18,2,4);c(4,0x2b000000);g.sti(15,2,4)
  else:
   g.ld(4,C['t']);g.lsh(4,4,28);g.sti(21,2,4);g.lsh(4,4,1);g.sti(22,2,4)
 g.if_(0,'NE',12,reset,kind='i')
 g.ld(4,C['lev']);get(5,0);f(4,4,'+',5);cn(4,'-',69);cn(4,'*',1/12);M.exp2(g,L,4,4);cn(4,'*',440/48000);put(8,4)
 # Interpolated, octave-banded harmonic tables. Gain ramps span one render block.
 for k in range(2 if logic else 3):
  get(4,8)
  if logic:
   get(3,1+k);g.lsh(3,3,2);c(10,DIV);i(3,10,'+',3)
   g.seti(1,3);g.ldi(5,0,1)
   f(4,4,'*',5)
  else:cn(4,'*',.5*(1<<k))
  c(10,LUT+(0 if logic else 8))
  for h in (16,8,4,2):
   fc(12,.40/h);g.if_(4,'GT',12,lambda:(c(12,16),i(10,10,'+',12)))
  if logic:
   get(3,4+k);g.lsh(3,3,2);i(10,10,'+',3)
  g.seti(1,10);g.ldi(10,0,1)
  if not logic:
   get(5,1+k);get(6,7);f(5,5,'*',6);cn(5,'*',.39)
   fc(12,.46);g.if_(4,'GT',12,lambda:fc(5,0))
   ramp(14,15,5,17+k)
  cn(4,'MIN',.46);cn(4,'*',4294967296);g.trunc(9,4);g.ldi(8,14+k,2)
  if logic and k:c(0,TMP);g.seti(3,0)
  else:buf(3)
  c(12,-25)
  if logic:fc(14,127.499);fc(15,127.5)
  begin('rank'+str(k))
  g.lsh(0,8,-25);g.lsh(0,0,2);i(3,10,'+',0)
  if logic:g.seti(1,3)
  else:g.e('F14 = F14 + F15, I1 = R3;')
  g.e('R1 = FEXT R8 BY 0:25;')
  g.e('F1 = FLOAT R1 BY R12, R2 = DM(0, I1);')
  g.e('R8 = R8 + R9, R3 = DM(1, I1);')
  f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3)
  if logic:
   f(2,2,'*',14);f(2,2,'+',15);g.trunc(2,2)
  elif k:
   g.e('F2 = F2 * F14, R6 = DM(0, I3);');f(2,2,'+',6)
  else:f(2,2,'*',14)
  end('rank'+str(k));g.stpost(3,2);g.sti(14+k,2,8)
 if logic:
  # Only the selected truth table executes. Duplicate the 8-bit word
  # and extract an eight-bit window starting at bit (8 - SHFT).
  get(11,6);c(12,(8<<6)+8);i(11,12,'-',11)
  get(5,7);fc(4,.0046);f(5,5,'*',4)
  g.ldi(14,17,2);f(15,5,'-',14);fc(0,1/32);f(15,15,'*',0);g.sti(17,2,5)
  g.ldi(8,18,2);g.ldi(7,19,2)
  c(0,TMP);g.seti(1,0);buf(3);fc(4,.004);fc(5,.78);c(9,0);c(10,255)
  c(13,8);get(3,3)
  labels=[g.label('truth') for op in range(4)];done=g.label('dcstate')
  for op in (1,2,3):
   c(12,op);g.e('COMP(R3,R12);');g.jump('EQ',labels[op])
  for op,opr in enumerate(('XOR','AND','OR','AND')):
   g.place(labels[op]);key='bool'+str(op);begin(key)
   g.e('F14 = F14 + F15, R1 = DM(I1, M6);')
   g.e('R1 = R1 OR LSHIFT R1 BY R13, R0 = DM(0, I3);')
   g.e('R1 = FEXT R1 BY R11;');i(2,0,opr,1)
   if op==3:i(2,2,'XOR',10)
   g.float_(2,2,9);f(3,2,'-',8);f(12,3,'*',4);f(3,3,'-',7)
   g.e('F3 = F3 * F5, F8 = F8 + F12;')
   f(7,7,'+',3);f(2,7,'*',14);end(key);g.stpost(3,2)
   if op<3:g.jump('',done)
  g.place(done);g.sti(18,2,8);g.sti(19,2,7)
 else:
  # One 512-sample history per lane. All fractional heads lag by >32 samples.
  g.ld(0,C['t']);g.lsh(0,0,11);c(10,RING);i(10,10,'+',0);put(9,10)
  g.ldi(8,20,2);g.lsh(0,8,2);i(0,10,'+',0);g.seti(4,0)
  c(12,32);i(0,8,'+',12);c(12,511);i(0,0,'AND',12);g.sti(20,2,0)
  c(12,0);g.float_(8,8,12);cn(8,'+',1024);put(10,8)
  get(4,4);f(4,4,'*',4);cn(4,'*',.90);cn(4,'+',.055);ramp(14,15,4,23)
  g.ldi(7,24,2);buf(3);buf(1);begin('tone')
  g.e('F14 = F14 + F15, R0 = DM(I3, M6);');f(0,0,'-',7);f(0,0,'*',14);f(7,7,'+',0)
  g.stpost(1,7);end('tone');g.stpost(4,7);g.sti(24,2,7)
  # Three offset slow vibratos plus faster, counter-rotating modulation.
  for m in range(2):
   get(4,5);cn(4,'*',4.2 if m else 1.02);cn(4,'+',3.4 if m else .15);cn(4,'*',4294967296/1500);g.trunc(4,4)
   g.ldi(8,21+m,2);i(8,8,'+',4);g.sti(21+m,2,8)
  for k in range(3):
   fc(4,224.)
   for m in range(2):
    g.ldi(8,21+m,2);c(12,((1 if not m else -1)*k*0x55555555)&0xffffffff);i(8,8,'+',12)
    g.lsh(0,8,-24);g.lsh(0,0,2);c(10,ft.SINE);i(0,10,'+',0);g.seti(1,0)
    g.e('R1 = FEXT R8 BY 0:24;');c(12,-24);g.float_(1,1,12);g.ldi(2,0,1);g.ldi(3,1,1)
    f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3);cn(2,'*',14 if m else 121);f(4,4,'+',2)
   ramp(14,15,4,25+k);get(8,10);f(8,8,'-',14);fc(9,1.);f(9,9,'-',15)
   # The base is naturally aligned to 2048 bytes. Mask to
   # bits 0..8; the two masked pointers wrap independently at 511.
   get(10,9);c(12,0);c(13,4);c(11,2044)
   c(0,TMP);g.seti(4,0)
   if k:g.seti(3,0)
   g.trunc(0,8);begin('tap'+str(k))
   if k:g.e('R2 = LSHIFT R0 BY 2, R6 = DM(I3, M6);')
   else:g.e('R2 = LSHIFT R0 BY 2;')
   i(3,13,'+',2);i(2,2,'AND',11);i(2,10,'OR',2);g.e('F1 = FLOAT R0 BY R12, I1 = R2;')
   i(0,3,'AND',11)
   g.e('R0 = R10 OR R0, R2 = DM(0, I1);')
   g.e('F1 = F8 - F1, I1 = R0;')
   g.e('F8 = F8 + F9, R3 = DM(0, I1);')
   f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3)
   if k:f(2,2,'+',6)
   end('tap'+str(k));g.e('R0 = TRUNC F8, DM(I4, M6) = R2;')
  g.ldi(8,28,2);c(12,16);get(4,6)
  g.if_(8,'LT',12,lambda:(g.inc(8),g.sti(28,2,8),fc(4,0.)),kind='i')
  ramp(14,15,4,29);buf(3);c(0,TMP);g.seti(4,0)
  # The dry copy is still in the output buffer in L1.
  buf(1);fc(6,.36);fc(7,.49);begin('mix')
  g.e('F14 = F14 + F15, R2 = DM(I1, M6);')
  g.e('F0 = F2 * F6, R3 = DM(I4, M6);')
  f(3,3,'*',7);f(3,3,'-',0);f(3,3,'*',14);f(2,2,'+',3)
  end('mix');g.stpost(3,2)
 g.jump_abs('',0xbe12bf,'normal output')
 return loc.asm(g,name,LOGIC if logic else STRING)
