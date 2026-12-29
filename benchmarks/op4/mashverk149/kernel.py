from loc115 import *
from dnfw.perc import machines as M,program as P,live
import frame48,layout131 as cy,west_layout as wv,loc115 as loc
from pathlib import Path
import struct
p=Path(__file__).resolve().parent
CODE=0x200c6e00
SPEED=0x200e5100
DIRWT=0x200e8c00
WT=0x8a000000
SCR=0x200bf000
def rates():
 return b''.join(struct.pack('<ff',1/(1.5*cy.duration(n)),1/(10800000*cy.beats[n>>3])) for n in range(128))
def voice():
 loc.p=p
 g=z.start('cycle')
 L=live.layout(sin=ft.SINE);C=L.C;L.T['exp2']=ft.EXP
 c=g.iconst;f=g.fop;i=g.iop;fc=g.fconst
 def k(r,op,x):
  fc(12,x);f(r,r,op,12)
 def get(r,j):g.ld(r,SCR+4*j)
 def put(j,r):g.st(SCR+4*j,r)
 def ctl(r,j):g.ld(r,C['c%d'%j])
 def branch(r,op,x,lab):
  c(12,x);g.e(f'COMP(R{r},R12);');g.jump(op,lab)
 from settings135 import BUS
 c(12,15);g.e('COMP(R0,R12);');g.jump_abs('EQ',sw(BUS),'BUS')
 c(12,14);g.e('COMP(R0,R12);');g.jump_abs('NE',sw(0x200e4000),'VECTOR/SPECTRAL/TWIN')
 g.ld(9,C['t']);P.t146(g,10,9);frame48.prepare(g)
 for j,slot in enumerate(cy.slots):

  frame48.fetch(g,slot);c(12,32512);i(4,4,'MIN',12)
  if j in (3,4,7,11,12,15,18,19):
   g.lsh(4,4,-8)
   if j in (7,15):c(12,11);i(4,4,'MIN',12)
  else:
   c(12,-8);g.float_(4,4,12)
   if j in (0,8,16,5,6,13,14,20,22):k(4,'-',64)
   if j in (5,6,13,14):k(4,'*',1/63)
   if j in (20,22):k(4,'*',.96/64)
   if j in (1,2,9,10,17,21,23):k(4,'*',1/127)
  g.st(C['c%d'%j],4)
 c(10,0);P.half(g,4,216,10);c(12,1200);g.if_(4,'LT',12,lambda:c(4,14400),kind='i')
 c(12,48000);g.if_(4,'GT',12,lambda:c(4,14400),kind='i')
 c(12,0);g.float_(4,4,12);put(0,4)
 g.ld(0,C['sbase']);g.seti(2,0)
 M.v(g,0,'on');c(12,1311)
 def reset():
  M.vs(g,'on',12);c(0,0)
  for j in range(14,28):g.sti(j,2,0)
  ctl(4,2);g.sti(15,2,4);ctl(4,10);g.sti(21,2,4)
  g.ld(4,C['t']);c(12,0x35ead7);i(4,12,'+',4);g.sti(18,2,4);c(12,0x617ab31);i(4,12,'+',4);g.sti(24,2,4)
 g.if_(0,'NE',12,reset,kind='i')
 def pitch():
  g.ld(4,C['lev']);f(4,4,'+',5);k(4,'-',69);k(4,'*',1/12);M.exp2(g,L,4,4)
  k(4,'*',440/48000);k(4,'MIN',.46)
 # Use OSC1 as the master even with zero level or no wavetable loaded.
 # Keep the phase overshoot at each crossing in Q30 and scale by f2/f1.
 # Work is entirely skipped for the default, free-running pair.
 ctl(4,18);c(12,64);g.e('COMP(R4,R12);');g.jump('LT','unsynced')
 ctl(5,0);pitch();k(4,'*',2**30);g.trunc(9,4);put(15,9)
 k(4,'MAX',1);M.recip(g,4,4);put(12,4)
 ctl(5,8);pitch();k(4,'*',2**30);get(5,12);f(6,4,'*',5)
 g.ld(0,C['sbase']);g.seti(2,0);g.ldi(8,14,2);g.lsh(8,8,2);g.lsh(8,8,-2)
 c(12,SCR+64);g.seti(1,12);get(9,15);c(10,1<<30);c(12,0)
 g.e('LCNTR = 32, DO syncend UNTIL LCE;')
 i(8,8,'+',9);i(0,8,'-',10);g.e('IF GE R8 = PASS R0;')
 i(1,0,'MAX',12);g.float_(1,1,12);f(1,1,'*',6);g.trunc(1,1)
 g.e('R0 = PASS R0;');g.e('IF LT R1 = PASS R0;')
 # Negative marks a free step. Zero is a valid reset phase.
 g.raw('syncend:');g.stpost(1,1)
 put(13,8)
 g.place('unsynced')
 # The mix is voice private, never read a previous voice's contents.
 g.ld(0,C['buf']);g.seti(3,0);c(0,0);c(5,32);g.loop_r(5,None,lambda:g.stpost(3,0))
 c(0,0);put(1,0)
 g.place('osc')
 get(0,1);g.lsh(2,0,5);c(12,C['c0']);i(2,12,'+',2);g.seti(4,2)
 g.lsh(2,0,3);g.lsh(9,0,4);i(2,9,'+',2);g.ld(9,C['sbase']);i(2,9,'+',2);g.seti(2,2)
 g.lsh(2,0,3);c(12,C['c20']);i(2,12,'+',2);g.seti(1,2);g.ldi(7,0,1);put(2,7);g.ldi(7,1,1);put(3,7)
 # 5 one-shots, 4 synced shapes, interpolated random, S&H and cross-table LFO.
 g.ldi(6,4,4);g.lsh(6,6,3);c(12,SPEED);i(6,12,'+',6);g.seti(1,6)
 g.ldi(7,7,4);g.ldi(6,0,1)
 def sync():
  g.ldi(6,1,1);get(4,0);f(6,6,'*',4)
 c(12,5);g.if_(7,'GE',12,sync,kind='i')
 g.ldi(4,17,2);g.ld(0,C['trig']);g.ifz(0,'NE',lambda:c(4,0))
 g.ldi(3,18,2)
 def random():
  g.sti(19,2,3)
  for sign in [13,-17,5]:
   g.lsh(1,3,sign);i(3,3,'XOR',1)
  g.sti(18,2,3)
 # Snapshot the active segment before advancing. A wrap updates the
 # endpoints of the NEXT block only, including an exact 1.0 -> 0.0.
 g.ifz(0,'NE',random)
 g.ldi(2,19,2);g.e('R14 = PASS R3;')
 f(5,4,'+',6)
 def wrap():
  fc(12,1)
  def wrapped():
   f(5,5,'-',12);random()
  g.if_(5,'GE',12,wrapped)
 c(12,5);g.if_(7,'GE',12,wrap,lambda:k(5,'MIN',1),kind='i');g.sti(17,2,5)
 branch(7,'EQ',11,'tablemod');branch(7,'GE',9,'random');branch(7,'EQ',7,'square')
 for shape in (2,6):branch(7,'EQ',shape,'triangle')
 for shape in (3,8):branch(7,'EQ',shape,'shapeend')
 branch(7,'EQ',4,'expup');fc(12,1);f(4,12,'-',4);branch(7,'NE',0,'shapeend')
 g.place('expup');f(4,4,'*',4);f(4,4,'*',4);g.jump('','shapeend')
 g.place('triangle');k(4,'*',2);k(4,'-',1);g.e('F4 = ABS F4;');fc(12,1);f(4,12,'-',4);g.jump('','shapeend')
 g.place('square');fc(12,.5);g.if_(4,'LT',12,lambda:fc(4,1),lambda:c(4,0));g.jump('','shapeend')
 g.place('random');g.lsh(3,14,-1);c(12,-31);g.float_(3,3,12)
 def interpolate():
  g.lsh(2,2,-1);c(12,-31);g.float_(2,2,12)
  f(3,3,'-',2);f(3,3,'*',4);f(3,3,'+',2)
 c(12,9);g.if_(7,'EQ',12,interpolate,kind='i')
 g.e('R4 = PASS R3;');g.jump('','shapeend')
 # Cross modulation reads the opposite base POS, never its modulated POS.
 # Use the same signed PCM as the audio oscillators, interpolating frames.
 g.place('tablemod')
 get(0,1);g.lsh(0,0,5);c(12,C['c10']);i(0,12,'-',0);g.seti(1,0)
 g.ldi(9,1,1);g.ldi(5,0,1);g.lsh(8,9,3);c(12,DIRWT);i(8,8,'+',12);g.seti(1,8)
 g.ldi(10,0,1);g.ifz(10,'EQ',lambda:(c(4,0),g.jump('','shapeend')))
 c(12,1);i(10,10,'-',12);c(12,0);g.float_(6,10,12);f(5,5,'*',6)
 g.trunc(0,5);g.float_(6,0,12);f(5,5,'-',6)
 c(12,1);i(1,12,'+',0);i(1,1,'MIN',10)
 g.lsh(9,9,18);c(12,WT);i(9,9,'+',12)
 k(4,'*',2048);g.trunc(2,4);c(12,2047);i(2,2,'AND',12)
 g.lsh(3,2,4);c(12,16);i(3,3,'AND',12);i(3,12,'-',3)
 g.lsh(2,2,-1);g.lsh(2,2,2);i(9,9,'+',2)
 for r in [0,1]:
  g.lsh(r,r,12);i(r,9,'+',r);g.seti(1,r);g.ldi(r,0,1)
  g.e(f'R{r} = LSHIFT R{r} BY R3;');c(12,0xffff0000);i(r,r,'AND',12);c(12,-32);g.float_(r,r,12)
 f(1,1,'-',0);f(1,1,'*',5);f(4,0,'+',1);k(4,'+',.5)
 g.place('shapeend')
 for par,depth,out in [(1,5,4),(2,6,5)]:
  g.ldi(5,par,4);g.ldi(6,depth,4);f(6,6,'*',4);f(5,5,'+',6);k(5,'MAX',0);k(5,'MIN',1);put(out,5)
 g.ldi(9,3,4);g.lsh(8,9,3);c(12,DIRWT);i(8,8,'+',12);g.seti(1,8)
 g.ldi(10,0,1);g.ldi(11,1,1);branch(10,'EQ',0,'empty')
 get(4,4);k(4,'*',.63);g.ldi(14,16,2);g.sti(16,2,4)
 i(0,4,'OR',14);g.jump('EQ','nextosc')
 f(15,4,'-',14);k(15,'*',1/32);put(6,14);put(7,15)
 put(8,11);c(12,1);i(10,10,'-',12);put(9,10)
 get(4,5);g.ldi(6,15,2);get(7,3);k(7,'*',-.992);k(7,'+',1);f(7,7,'*',7);k(7,'MAX',.003)
 f(4,4,'-',6);f(4,4,'*',7);f(4,4,'+',6);k(4,'MAX',0);k(4,'MIN',1);g.sti(15,2,4)
 get(10,9);c(12,0);g.float_(6,10,12);f(4,4,'*',6);g.trunc(0,4);g.float_(6,0,12);f(13,4,'-',6)
 c(12,1);i(1,12,'+',0);i(1,1,'MIN',10)
 g.ldi(9,3,4);g.lsh(9,9,18);c(12,WT);i(9,9,'+',12)
 for r in (0,1):
  g.lsh(2,r,12);i(2,9,'+',2);put(10+r,2)
 def mix():
  g.ld(0,C['buf']);g.seti(3,0);g.seti(4,0)
 g.ldi(5,0,4);pitch();k(4,'*',2**30);g.trunc(9,4)
 get(10,10);get(11,11);get(14,6);get(15,7);get(7,2);get(6,8);g.ldi(8,14,2);mix()
 def pcm141(mode):
  g.e(f'LCNTR = 32, DO wtend{mode} UNTIL LCE;')
  g.lsh(0,8,2);g.lsh(0,0,-1);c(12,-31);g.float_(0,0,12)
  fc(12,1);f(1,12,'-',0);f(1,1,'*',0);f(1,1,'*',7);f(0,0,'+',1)
  k(0,'*',2048);k(0,'MIN',2047.9998779296875)
  g.trunc(1,0);c(12,0);g.float_(2,1,12);f(0,0,'-',2)
  # Even positions contain both neighbours in one aligned word per
  # frame. At odd positions the second word wraps inside each 2048 PCM cycle.
  def pair():
   for base,dst in [(10,4),(11,5)]:
    i(dst,base,'+',2);g.seti(1,dst);g.ldi(dst,0,1)
  g.lsh(2,1,-1);g.lsh(2,2,2);pair()
  c(12,1);i(1,1,'AND',12);g.jump('NE',f'odd{mode}')
  g.lsh(1,4,16);g.lsh(3,5,16);c(12,0xffff0000)
  i(4,4,'AND',12);i(5,5,'AND',12);g.jump('',f'adjacent{mode}')
  g.place(f'odd{mode}');c(12,0xffff0000);i(1,4,'AND',12);i(3,5,'AND',12)
  c(12,4);i(2,12,'+',2);c(12,4092);i(2,2,'AND',12);pair()
  g.lsh(4,4,16);g.lsh(5,5,16)
  g.place(f'adjacent{mode}');c(12,-31)
  for a,b in ((1,3),(4,5)):
   g.float_(a,a,12);g.float_(b,b,12)
   f(b,b,'-',a);f(b,b,'*',13);f(a,a,'+',b)
  g.e('R2 = PASS R1;')
  f(4,4,'-',2);f(4,4,'*',0);f(4,4,'+',2);f(4,4,'*',6)
  i(8,8,'+',9)
  if mode:
   g.ldpost(5,5);g.e('R5 = PASS R5;');g.e('IF GE R8 = PASS R5;')
  f(14,14,'+',15);f(4,4,'*',14);g.ldpost(1,4);f(4,4,'+',1)
  g.raw(f'wtend{mode}:');g.stpost(3,4)
 get(0,1);g.ifz(0,'EQ',lambda:g.jump('','free141'))
 ctl(0,18);c(12,64);g.e('COMP(R0,R12);');g.jump('LT','free141')
 c(12,SCR+64);g.seti(5,12);pcm141(1);g.jump('','store141')
 g.place('free141');pcm141(0)
 g.place('store141');g.sti(14,2,8);g.jump('','nextosc')
 g.place('empty');c(0,0);g.sti(16,2,0)
 g.place('nextosc');get(0,1);g.inc(0);put(1,0);branch(0,'EQ',1,'osc')
 # SUB remains audible with either wavetable missing. Pitch follows the note.
 g.ld(0,C['sbase']);g.seti(2,0)
 ctl(4,18);c(12,64);g.if_(4,'GE',12,lambda:(get(8,13),g.sti(14,2,8)),kind='i')
 ctl(4,17);k(4,'*',.50);g.ldi(14,27,2);g.sti(27,2,4);i(0,4,'OR',14);g.jump('EQ','done')
 f(15,4,'-',14);k(15,'*',1/32);put(6,14);put(7,15)
 ctl(5,16);fc(12,0);g.if_(5,'GT',12,lambda:k(5,'*',64/63))
 pitch()
 ctl(0,19);g.lsh(0,0,-5);c(12,2);g.if_(0,'LT',12,lambda:(c(12,1),i(0,12,'-',0)),kind='i');g.lsh(10,0,9);g.lsh(0,0,2);i(1,10,'+',0);c(12,wv.BANK);i(10,12,'+',1)
 for h in (16,8,4,2):
  fc(12,.39/h);g.if_(4,'GT',12,lambda:(c(12,2064),i(10,10,'+',12)))
 k(4,'*',2**32);g.trunc(9,4);g.ldi(8,26,2);get(14,6);get(15,7);mix()
 c(12,-25);g.e('LCNTR = 32, DO subend UNTIL LCE;')
 g.lsh(0,8,-25);g.lsh(0,0,2);g.lsh(1,8,7);g.lsh(1,1,-7);g.float_(1,1,12)
 i(3,10,'+',0);g.seti(1,3);g.ldi(2,0,1);g.ldi(3,1,1);f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3)
 i(8,8,'+',9);f(14,14,'+',15);f(2,2,'*',14);g.ldpost(1,4);f(2,2,'+',1);g.raw('subend:');g.stpost(3,2);g.sti(26,2,8)
 g.place('done');g.jump_abs('',0xbe12bf,'normal output')
 return loc.asm(g,'cycle',CODE)
