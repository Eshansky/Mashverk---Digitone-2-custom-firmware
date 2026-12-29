from kernel import *
from settings135 import *
from dnfw.perc import costs
import drum_layout as dr,hashlib
STRING=0x200ec000
LOGIC=0x200e7c20
RING=0x200ee000
ENTRY=0x200e7c00
def engine(logic):
 name='logic142' if logic else 'string142'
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
   get(3,1+k);fc(5,1.)
   for d in range(1,8):
    c(12,d);g.if_(3,'EQ',12,lambda:fc(5,1/(d+1)),kind='i')
   f(4,4,'*',5)
  else:cn(4,'*',.5*(1<<k))
  c(10,wv.BANK+(0 if logic else 1032))
  for h in (16,8,4,2):
   fc(12,.40/h);g.if_(4,'GT',12,lambda:(c(12,2064),i(10,10,'+',12)))
  if logic:
   get(3,4+k);g.lsh(0,3,9);g.lsh(3,3,2);i(10,10,'+',0);i(10,10,'+',3)
  else:
   get(5,1+k);get(6,7);f(5,5,'*',6);cn(5,'*',.39)
   fc(12,.46);g.if_(4,'GT',12,lambda:fc(5,0))
   ramp(14,15,5,17+k)
  cn(4,'MIN',.46);cn(4,'*',4294967296);g.trunc(9,4);g.ldi(8,14+k,2)
  if logic and k:c(0,SCR+64);g.seti(3,0)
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
  # XOR, AND, OR, NAND via a decomposed two-input truth table.
  get(3,3);c(8,0);c(9,255);c(10,0)
  c(12,0);g.if_(3,'EQ',12,lambda:(c(8,255),c(9,0)),kind='i')
  c(12,2);g.if_(3,'EQ',12,lambda:c(8,255),kind='i')
  c(12,3);g.if_(3,'EQ',12,lambda:c(10,255),kind='i')
  get(11,6);c(12,8);i(12,11,'-',12)
  get(5,7);fc(4,.0046);f(5,5,'*',4)
  g.ldi(14,17,2);f(15,5,'-',14);fc(0,1/32);f(15,15,'*',0);g.sti(17,2,5)
  g.ldi(6,18,2);g.ldi(7,19,2)
  c(0,SCR+64);g.seti(1,0);buf(3);fc(13,.004);fc(5,.78);c(4,0)
  begin('boolean')
  g.ldpost(1,1);g.ldi(0,0,3)
  g.e('R2 = LSHIFT R1 BY R11;');g.e('R3 = LSHIFT R1 BY R12;')
  i(2,2,'OR',3);g.e('R1 = FEXT R2 BY 0:8;')
  i(2,0,'XOR',1);i(3,0,'AND',1);i(2,2,'AND',8);i(3,3,'AND',9);i(2,2,'XOR',3);i(2,2,'XOR',10)
  g.float_(2,2,4);f(14,14,'+',15)
  f(3,2,'-',6);f(0,3,'*',13);f(6,6,'+',0);f(3,3,'-',7);f(3,3,'*',5);f(7,7,'+',3)

  f(2,7,'*',14);end('boolean');g.stpost(3,2)
  g.sti(18,2,6);g.sti(19,2,7)
 else:
  # One 512-sample history per lane. All fractional heads lag by >32 samples.
  g.ld(0,C['t']);g.lsh(0,0,11);c(10,RING);i(10,10,'+',0);put(9,10)
  g.ldi(8,20,2);g.lsh(0,8,2);i(0,10,'+',0);g.seti(4,0)
  c(12,32);i(0,8,'+',12);c(12,511);i(0,0,'AND',12);g.sti(20,2,0)
  c(12,0);g.float_(8,8,12);cn(8,'+',1024);put(10,8)
  get(4,4);f(4,4,'*',4);cn(4,'*',.90);cn(4,'+',.055);ramp(14,15,4,23)
  g.ldi(7,24,2);buf(3);begin('tone')
  g.ldpost(0,3);f(14,14,'+',15);f(0,0,'-',7);f(0,0,'*',14);f(7,7,'+',0)
  end('tone');g.stpost(4,7);g.sti(24,2,7)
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
   get(10,9);c(11,511);c(12,0);c(13,1)
   c(0,SCR+64);g.seti(4,0)
   begin('tap'+str(k))
   g.trunc(0,8);g.float_(1,0,12);f(1,8,'-',1);f(8,8,'+',9)
   i(2,0,'AND',11);g.lsh(2,2,2);i(2,10,'+',2);g.seti(1,2)
   i(0,13,'+',0);i(0,0,'AND',11);g.lsh(0,0,2);i(0,10,'+',0);g.ldi(2,0,1);g.seti(1,0);g.ldi(3,0,1)
   f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3)
   if k:g.ldi(6,0,4);f(2,2,'+',6)
   end('tap'+str(k));g.stpost(4,2)
  g.ldi(8,28,2);c(12,16);get(4,6)
  g.if_(8,'LT',12,lambda:(g.inc(8),g.sti(28,2,8),fc(4,0.)),kind='i')
  ramp(14,15,4,29);buf(3);c(0,SCR+64);g.seti(4,0)
  g.ldi(8,20,2);c(12,32);i(8,8,'-',12);c(12,511);i(8,8,'AND',12);g.lsh(8,8,2);get(10,9);i(0,10,'+',8);g.seti(1,0)
  fc(6,.36);fc(7,.49);begin('mix')
  g.ldpost(2,1);g.ldpost(3,4);f(14,14,'+',15);f(0,2,'*',6);f(3,3,'*',7);f(3,3,'-',0);f(3,3,'*',14);f(2,2,'+',3)
  end('mix');g.stpost(3,2)
 g.jump_abs('',0xbe12bf,'normal output')
 return loc.asm(g,name,LOGIC if logic else STRING)
def build():
 loc.p=p
 old=(p.parent/'wt141s/final7.bin').read_bytes()
 assert hashlib.sha256(old).hexdigest()=='5ba5ad3b4b365b7cc5c2f4629b5861ce7deb4552c79b2814527007a4bbfffdee'
 fw=bytearray(old)
 assert bs.read_span(fw,ENTRY,32)==bytes.fromhex('3e06be000037')+bytes(26)
 g=z.start('route142');g.iconst(12,16);g.e('COMP(R0,R12);');g.jump_abs('EQ',sw(STRING),'string');g.jump_abs('GT',sw(LOGIC),'logic');g.jump_abs('',sw(CODE),'old')
 route=loc.asm(g,'route142',ENTRY);assert len(route)<=32
 bs.write_span(fw,ENTRY,route.ljust(32,bytes(1)))
 needle=bytes.fromhex('8c0f13002cc3');assert fw.count(needle)==17
 fw=fw.replace(needle,bytes.fromhex('8c0f15002cc3'))
 for t in (20,21):
  for at,v in [(D.dm_to_load(D.LOOKUP16_DM)+4*t,5),(D.dm_to_load(ft.COST)+4*t,fixed135[t]),(D.WORST_DDR+4*(costs.MNM_BASE+t),peak135[t])]:
   bs.write_span(fw,at,struct.pack('<I',v))
 blob=b''
 for at,cap,val in [(STRING,8192,engine(False)),(LOGIC,4064,engine(True)),(RING,32768,None)]:
  for h in bs.walk(fw).blocks:assert h.target+h.count<=at or h.target>=at+cap,(h,hex(at))
  if val:
   print(hex(at),len(val),'of',cap);assert len(val)<=cap;blob+=bs.block(at,val+bytes(-len(val)%32))
  else:blob+=bs.block(at,flags=bs.FLAG_FILL,count=cap)
 out=D._finish(bs.insert_before_final(fw,blob))
 (p/'final7.bin').write_bytes(out)
 print(len(out),hashlib.sha256(out).hexdigest())
if __name__=='__main__':build()
