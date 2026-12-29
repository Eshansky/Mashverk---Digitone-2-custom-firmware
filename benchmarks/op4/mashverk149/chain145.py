"""HW146 group chain. No program, mirror or audio buffer of a synth lane is borrowed."""
from bus144 import *
import math,peq70
# L2 between the end of the native boot stream and the relocated voice buffers.
RING=0x20088400 # 8 x 1024 samples
STD=0x20090400
ST=0x20092400
FX=0x20092c00
SEND=0x20093c00
RETURN=0x20094000
SUM=0x20094400
LUT=0x20094800
HOOK=0x1c1b54
def sides(g,post):
 # All neutral, common case. Otherwise run only the selected stages.
 c=g.iconst;i=g.iop;e=g.e
 g.ldi(0,9,0);c(12,0x7f7f);i(0,0,'AND',12);c(12,127);i(0,0,'XOR',12)
 g.ldi(1,19,0);g.ldi(3,20,0);i(1,1,'OR',3);g.ldi(3,21,0);i(1,1,'OR',3)
 c(12,0x7f00);i(1,1,'AND',12);i(1,1,'OR',0)
 c(3,int(post));g.st(META+80,3);g.ifz(1,'NE',lambda:g.jump_abs('',sw(FX),'pre/post'))
def output(g):
 c=g.iconst;i=g.iop;f=g.fop;e=g.e;fc=g.fconst
 # Ramp only moving gains, including envelopes. Preserve constant unity.
 g.ldi(7,2,2);g.ldi(6,4,0);g.ldi(8,5,0)
 for k in (6,8):
  c(12,16129);i(k,k,'MIN',12);c(12,0);g.float_(k,k,12);fc(12,1/11000);f(k,k,'*',12)
 g.ldi(10,55,2);g.ldi(11,56,2);g.sti(55,2,6);g.sti(56,2,8)
 g.ldi(0,57,2);c(1,1);g.sti(57,2,1)
 g.ifz(0,'EQ',lambda:g.jump('','stable'))
 e('COMP(R10,R6);');g.jump('NE','moving');e('COMP(R11,R8);');g.jump('EQ','stable')
 g.place('moving');g.seti(1,7);g.seti(4,7)
 f(6,6,'-',10);f(8,8,'-',11);fc(12,1/32);f(6,6,'*',12);f(8,8,'*',12)
 e('LCNTR = 32, DO movend UNTIL LCE;')
 f(10,10,'+',6);g.ldi(1,32,1);e('F11 = F11 + F8, R0 = DM(I1,M6);')
 f(0,0,'*',10);f(1,1,'*',11);g.sti(32,4,1);g.raw('movend:');g.stpost(4,0)
 g.jump('','sends');g.place('stable')
 fc(12,1);e('COMP(R6,R12);');g.jump('NE','trim');e('COMP(R8,R12);');g.jump('EQ','sends')
 g.place('trim');g.seti(1,7);g.seti(4,7)
 e('LCNTR = 32, DO trimend UNTIL LCE;')
 g.ldi(1,32,1);g.ldpost(0,1);f(1,1,'*',8);f(0,0,'*',6);g.sti(32,4,1);g.raw('trimend:');g.stpost(4,0)
 g.place('sends')
 g.ldi(0,19,0);g.ldi(1,20,0);i(0,0,'OR',1);g.ldi(1,21,0);i(0,0,'OR',1)
 c(12,127);i(0,0,'AND',12);g.jump_abs('NE',sw(SEND),'add sends')
# Native voice sends at 127 are -23 dB relative to the track sum.
# Fold the square root into the multiplier, preserving latency and cost.
def push(trim_db=-23):
 g=z.start('sends145');c=g.iconst;i=g.iop;f=g.fop;e=g.e;fc=g.fconst
 for j in range(3):
  g.ldi(1,19+j,0);c(12,127);i(1,1,'AND',12);g.jump('EQ','nosend'+str(j))
  c(12,0);g.float_(1,1,12);fc(12,(10**(trim_db/40))/127);f(1,1,'*',12);f(1,1,'*',1)
  g.seti(1,7);c(4,SUM+256*j);g.seti(4,4)
  e(f'LCNTR = 64, DO addsend{j} UNTIL LCE;')
  g.ldpost(0,1);e('F0 = F0 * F1, R3 = DM(0,I4);');f(0,0,'+',3)
  g.raw(f'addsend{j}:');g.stpost(4,0)
  g.ld(0,META+84);c(12,1<<j);i(0,0,'OR',12);g.st(META+84,0)
  g.place('nosend'+str(j))
 g.jump_abs('',sw(CODE)+12,'next group')
 return loc.asm(g,'sends145',SEND)
def pull():
 # Preserve site registers, then replay the displaced PEYEN instruction.
 g=z.start('ingress145');c=g.iconst;i=g.iop;f=g.fop;e=g.e
 for k in (0,1,2,3,12):g.st(SAVE+4*k,k)
 g.ld(3,META+84);g.ifz(3,'EQ',lambda:g.jump('','nothing'))
 for k in (0,1):e(f'R0 = I{k};');g.st(SAVE+64+4*k,0)
 c(2,0);g.st(META+84,2)
 for j,addr in enumerate((0x25af68,0x25b268,0x25b568)):
  c(12,1<<j);i(0,3,'AND',12);g.jump('EQ','absent'+str(j))
  c(0,SUM+256*j);g.seti(0,0);c(1,addr);g.seti(1,1)
  e(f'LCNTR = 64, DO ingressend{j} UNTIL LCE;')
  g.ldi(0,0,0);g.ldpost(1,1);f(0,0,'+',1);g.sti(-1,1,0)
  g.raw(f'ingressend{j}:');g.stpost(0,2);g.place('absent'+str(j))
 for k in (0,1):g.ld(0,SAVE+64+4*k);g.seti(k,0)
 g.place('nothing')
 for k in (0,1,2,3,12):g.ld(k,SAVE+4*k)
 g.ld(15,0x257980);g.jump_abs('',HOOK+3,'resume')
 x=loc.asm(g,'ingress145',RETURN)
 assert x[-12:-6]==inst(0x100f,0x257980),x[-12:].hex()
 return x[:-12]+bytes.fromhex('021420000000')+x[-6:]
def prologue(g):
 c=g.iconst;e=g.e;i=g.iop
 g.st(META+40,9);e('R0 = I0;');g.st(META+44,0);c(0,0);g.st(META+48,0)
 g.place('side')
 g.ld(0,META+44);g.seti(0,0);g.ld(0,META+40);g.seti(2,0)
 g.ld(0,META+12);g.lsh(0,0,1);g.ld(1,META+48);g.ipass(12,0);i(0,12,'+',1)
 g.lsh(0,0,8);c(12,ST);i(0,12,'+',0);g.seti(3,0)
 g.ldi(7,2,2);g.lsh(1,1,7);g.ipass(12,7);i(7,12,'+',1);g.seti(4,7);g.seti(5,7)
 # independent track + filter tokens, and block epoch for stale states
 g.ldi(0,1,2);g.lsh(0,0,8);g.ldi(1,6,0);i(0,0,'OR',1)
 g.ldi(1,62,3);g.sti(62,3,0);e('COMP(R0,R1);');g.jump('NE','reset')
 g.ldi(0,63,3);g.ld(1,META+36);i(0,1,'-',0);c(12,1);e('COMP(R0,R12);');g.jump('LE','alive')
 g.place('reset');e('I1 = I3;');c(0,0);e('LCNTR = 62, DO refresh UNTIL LCE;');g.raw('refresh:');g.stpost(1,0)
 g.place('alive');g.ld(0,META+36);g.sti(63,3,0)
def epilogue(g,aux=False):
 g.place('done');g.ld(0,META+48);g.inc(0);g.st(META+48,0);g.iconst(12,2);g.e('COMP(R0,R12);');g.jump('LT','side')
 g.ld(9,META+40);g.seti(2,9);g.ld(0,META+44);g.seti(0,0);g.ldi(7,2,2)
 if aux:
  g.ld(0,META+80);g.ifz(0,'EQ',lambda:g.jump_abs('',sw(CODE)+15,'filter'))
  g.jump_abs('',sw(CODE)+18,'insert')
 else:g.jump_abs('',sw(CODE)+6,'post')
def filt():
 g=z.start('filters145');e=g.e;f=g.fop;i=g.iop;c=g.iconst;fc=g.fconst
 prologue(g)
 def read(r,j):g.ldi(r,j,3)
 def save(j,r):g.sti(j,3,r)
 def knob(r,j,b=0):
  g.ldi(r,j,0)
  if b:g.lsh(r,r,-8)
  c(12,127);i(r,r,'AND',12)
 def table(r,v,base,col):
  g.lsh(0,v,4);c(12,base);i(0,12,'+',0);g.seti(1,0);g.ldi(r,col,1)
 def real(r,fac):
  c(12,0);g.float_(r,r,12);fc(12,fac);f(r,r,'*',12)
 def rec(d,s):
  e(f'F11 = RECIPS F{s};');f(d,s,'*',11);fc(12,2);f(d,12,'-',d);f(d,d,'*',11)
 def branch(n,label):c(12,n);e('COMP(R4,R12);');g.jump('EQ',label)
 g.ldi(4,6,0);branch(7,'peq');branch(3,'comb');branch(5,'comb')
 knob(2,7);table(5,2,0x200e7400,0)
 knob(6,8);knob(7,22)
 # TPT SVF uses 2 integrators per stage. All coefficients computed once per block.
 fc(8,1);fc(9,0);fc(10,0)
 branch(2,'eq');branch(4,'legacy')
 real(6,1.89/127);fc(12,2);f(6,12,'-',6)
 branch(1,'cascade');branch(6,'lpg')
 # MM: LP/BP/HP continuous morph. 
 real(7,2/127);fc(12,1);f(8,12,'-',7);f(10,7,'-',12);fc(12,0)
 f(8,8,'MAX',12);f(10,10,'MAX',12);fc(12,1);f(9,12,'-',8);f(9,9,'-',10);g.jump('','coeff')
 g.place('legacy');real(6,1.84/127);fc(12,2);f(6,12,'-',6);c(12,1);e('COMP(R7,R12);');g.jump('LT','coeff')
 g.jump('GT','cascade');fc(8,0);fc(10,1);g.jump('','coeff')
 g.place('eq');table(8,6,0x200e0270,0);table(10,6,0x200e0270,1);table(6,7,0x200e0270,3)
 f(6,6,'*',10);f(9,8,'*',6);fc(10,1);fc(8,1);g.jump('','coeff')
 g.place('lpg');real(7,.7/127);f(6,6,'+',7);real(2,1/127);f(8,2,'*',2);fc(12,.04);f(8,8,'MAX',12);g.jump('','coeff')
 g.place('cascade');fc(8,1);fc(9,0);fc(10,0)
 g.place('coeff')
 # y = hp*H + lp*L + bp*B. EQ adds input plus weighted bp.
 c(12,2);e('COMP(R4,R12);');g.jump('NE','normal');f(9,9,'+',6)
 g.place('normal')
 f(2,5,'+',6);f(2,2,'*',5);fc(12,1);f(2,2,'+',12);rec(3,2)
 f(2,6,'*',10);f(9,9,'-',2);f(8,8,'-',10)
 f(7,3,'*',5);f(5,5,'+',5);fc(14,4)
 read(0,0);read(1,1)
 fc(15,.5);e('LCNTR = 32, DO svend UNTIL LCE;');g.ldpost(2,4)
 def band():
  f(11,2,'-',1);f(12,0,'*',3);f(11,11,'*',7);f(11,11,'+',12)
  f(12,11,'+',11);f(0,12,'-',0);f(12,5,'*',11);f(1,1,'+',12)
  f(12,12,'*',15);f(12,1,'-',12)
 band()
 f(12,12,'*',8);f(11,11,'*',9);f(2,2,'*',10);f(2,2,'+',12);f(2,2,'+',11);e('F2 = CLIP F2 BY F14;')
 g.raw('svend:');g.stpost(5,2);save(0,0);save(1,1)
 branch(1,'second');c(12,4);e('COMP(R4,R12);');g.jump('NE','done')
 knob(4,22);c(12,2);e('COMP(R4,R12);');g.jump('LT','done')
 g.place('second');read(0,2);read(1,3);e('I4 = I5;');e('R0 = I4;');c(12,-128);i(0,12,'+',0);g.seti(4,0);read(0,2);e('I5 = I4;')
 e('LCNTR = 32, DO sv4end UNTIL LCE;');g.ldpost(2,4);band();e('F12 = CLIP F12 BY F14;')
 g.raw('sv4end:');g.stpost(5,12);save(2,0);save(3,1);g.jump('','done')
 g.place('comb')
 # Avoid leaking a previous delay line after a patch change. Only read
 # samples written since the owner token changed.
 g.ld(2,META+12);g.lsh(2,2,1);g.ld(1,META+48);g.ipass(12,2);i(2,12,'+',1)
 g.lsh(2,2,12);c(12,RING);i(2,12,'+',2)
 knob(1,7);table(7,1,LUT,0);knob(6,8);real(6,.985/127)
 c(12,3);e('COMP(R4,R12);');g.jump('NE','positive');fc(12,-1);f(6,6,'*',12)
 g.place('positive');knob(1,22);table(5,1,LUT,1)
 read(0,0);read(1,1);read(3,2);c(8,4092);fc(9,3);c(10,4096)
 e('LCNTR = 32, DO combend UNTIL LCE;')
 i(11,0,'-',7);i(11,11,'AND',8);i(11,11,'+',2);g.seti(1,11);g.ldi(11,0,1)
 e('COMP(R1,R7);');e('IF LT R11 = R11 - R11;')
 f(11,11,'-',3);f(11,11,'*',5);f(3,3,'+',11);g.ldpost(4,4)
 f(11,3,'*',6);f(4,4,'+',11);e('F4 = CLIP F4 BY F9;')
 g.ipass(12,0);i(11,12,'+',2);g.seti(1,11);g.sti(0,1,4)
 c(12,4);i(0,12,'+',0);i(0,0,'AND',8);i(1,12,'+',1);i(1,1,'MIN',10)
 g.raw('combend:');g.stpost(5,4);save(0,0);save(1,1);save(2,3);g.jump('','done')
 g.place('peq')
 # Reuse the original shelf and the two bell sections, including slew.
 source=inspect.getsource(peq70.emit)
 s=source[source.index(' def lookup'):source.index(' # I3')]+source[source.index(' read(11,7)'):]
 env=dict(peq70.__dict__);env['slots']=peq70.slots
 mapping={69:(2,1),72:(8,1),74:(23,1),68:(8,0),66:(22,0),71:(3,1),67:(7,0),73:(22,1)}
 def param(r,j):
  # Original caller shifts the Q8 word down by eight.
  knob(r,*mapping[j]);g.lsh(r,r,8)
 class Ops:
  def recip(self,g,d,s):rec(d,s)
 exec('def run(p,f,base,param,save,read,skip,M):\n'+s,env)
 env['run'](g,f,0x200e0270,param,save,read,'done',Ops())
 epilogue(g)
 return loc.asm(g,'filters145',STD)
def helpers():
 g=z.start('shape145');e=g.e;f=g.fop;i=g.iop;c=g.iconst;fc=g.fconst
 prologue(g)
 def mask(r,v):c(12,v);i(r,r,'AND',12)
 def knob(r,j):
  g.ldi(r,j,0);g.lsh(r,r,-8);mask(r,127)
 def real(r,fac):
  c(12,0);g.float_(r,r,12);fc(12,fac);f(r,r,'*',12)
 def pos():
  g.ld(14,META+48);g.ldi(13,2,2);g.lsh(14,14,7);i(13,14,'+',13);g.seti(4,13);g.seti(5,13)
 def stage(j,skip):
  g.ldi(0,j,0);g.lsh(0,0,-7);mask(0,1);g.ld(1,META+80);e('COMP(R0,R1);');g.jump('NE',skip)
 def coeff(r):
  c(12,0);i(r,r,'MAX',12);c(12,127);i(r,r,'MIN',12)
  g.lsh(r,r,4);c(12,LUT);i(r,12,'+',r);g.seti(1,r);g.ldi(r,1,1)
 stage(9,'redux')
 g.ldi(0,9,0);mask(0,0x7f7f);c(12,127);e('COMP(R0,R12);');g.jump('EQ','redux')
 knob(6,9);g.ldi(7,9,0);mask(7,127);g.ipass(12,6);i(7,12,'+',7)
 g.ldi(8,23,0);mask(8,127);g.ifz(8,'NE',lambda:g.jump('','spread'));c(8,64)
 # The immediate ASHIFT form emitted by selas decodes as EXP on this
 # target. Shift the unsigned 7-bit control first, then subtract the
 # half-range. This preserves floor((raw - 64) / 2) for both signs.
 g.place('spread');g.lsh(8,8,-1);c(12,-32);i(8,12,'+',8)
 g.ld(0,META+48);g.ifz(0,'EQ',lambda:g.jump('','left'));c(12,0);i(8,12,'-',8)
 g.place('left');i(6,8,'+',6);i(7,8,'+',7);coeff(6);coeff(7)
 g.ldi(8,32,3);g.ldi(9,33,3)
 e('LCNTR = 32, DO baseend UNTIL LCE;')
 g.ldpost(0,4);f(1,0,'-',8);f(2,1,'*',6);f(8,8,'+',2);f(1,1,'-',9);f(1,1,'*',7);f(9,9,'+',1)
 g.raw('baseend:');g.stpost(5,9);g.sti(32,3,8);g.sti(33,3,9)
 g.place('redux');stage(19,'drive');knob(6,19);knob(7,20);i(0,6,'OR',7);g.jump('EQ','drive');pos()
 g.ifz(6,'EQ',lambda:g.jump('','onlyrate'));g.lsh(6,6,-3);c(12,15);i(6,12,'-',6)
 c(12,1);e('R6 = LSHIFT R12 BY R6;');real(6,1);M._recip_inline(g,10,6,13)
 g.jump('','both');g.place('onlyrate');c(6,0);g.place('both');g.ldi(8,34,3);g.ldi(9,35,3)
 e('R7 = R7 * R7 (SSI);');g.lsh(7,7,-7);c(12,1);i(7,12,'+',7)
 c(12,0);g.ifz(6,'EQ',lambda:g.jump('','nobits'))
 for k in (1,0):
  if not k:g.place('nobits')
  e(f'LCNTR = 32, DO resend{k} UNTIL LCE;')
  g.ldpost(0,4)
  if k:
   f(0,0,'*',6);e('R0 = FIX F0 BY R12;');g.float_(0,0,12);f(0,0,'*',10)
  e('R8 = R8 - 1;');e('IF LE R9 = PASS R0;');e('R8 = PASS R8;');e('IF LE R8 = PASS R7;')
  g.raw(f'resend{k}:');g.stpost(5,9)
  if k:g.jump('','bitend')
 g.place('bitend');g.sti(34,3,8);g.sti(35,3,9)
 g.place('drive');stage(21,'done');knob(6,21);g.ifz(6,'EQ',lambda:g.jump('','done'))
 pos();real(6,1/127);f(6,6,'*',6);fc(12,15);f(6,6,'*',12);fc(12,1);f(6,6,'+',12);fc(10,1.5);fc(11,4/27);fc(12,1)
 e('LCNTR = 32, DO drvlast UNTIL LCE;')
 g.ldpost(0,4);f(0,0,'*',6);e('F0 = CLIP F0 BY F10;');f(1,0,'*',0);f(1,1,'*',11);f(1,12,'-',1);f(0,0,'*',1)
 g.raw('drvlast:');g.stpost(5,0)
 epilogue(g,True)
 return loc.asm(g,'shape145',FX)
def build(data):
 def pad(b):return b+bytes(-len(b)%32)
 a=D.sw_to_load(HOOK)
 assert bs.read_span(data,a,6)==bytes.fromhex('021420000000')
 bs.write_span(data,a,jump(sw(RETURN)))
 bank=b''.join(struct.pack('<Ifff',min(1023,max(2,round(48000/(46*2**(v/15)))))*4,1.0 if v==127 else 1-math.exp(-2*math.pi*20*1000**(v/127)/48000),0.,0.)for v in range(128))
 ranges=[(RING,32768),(STD,pad(filt())),(ST,2048),(FX,pad(helpers()+bytes(12*6))),(SEND,pad(push())),(RETURN,pad(pull())),(SUM,768),(LUT,bank)]
 parts=b''
 for idx,(a,v) in enumerate(ranges):
  n=v if type(v)==int else len(v)
  print('block',hex(a),n)
  assert a+n<=(ranges[idx+1][0]if idx+1<len(ranges) else 0x20098400)
  assert all(b.target+b.count<=a or b.target>=a+n for b in bs.walk(base).blocks)
  parts+=bs.block(a,flags=bs.FLAG_FILL,count=v) if type(v)==int else bs.block(a,v)
 return parts
