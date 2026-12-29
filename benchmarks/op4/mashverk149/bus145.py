"""Emit a post-voice stereo return, with atomic routing at the track mixer."""
from kernel import *
from loc115 import inst
import hashlib,inspect,sys
import engine as twin
loc.p=p
SITE=0x1c1fef
CODE=0x200ecb80
STATE=0x200e8300
SAVE=STATE+1024
CACHE=SAVE+128
TMP=CACHE+384
META=TMP+384
STAGE=0x200e5500
EXT=0x200adc60
FEND=0xbed4d3
MAIN=0x258f68
GR=0x200e9700
flag=META+16
ref=p.parent/'wt143f'
base=(ref/'final7.bin').read_bytes()
assert hashlib.sha256(base).hexdigest()=='91638a5da220d9691019ac8427f2f9126df6f5594da87e6668c5bffb80d03ce1'
assert META+224<=0x200e8c00
def rx(g):
 c=g.iconst;i=g.iop;e=g.e
 # The current half page is also used by the TWIN receiver. Read only its
 # auxiliary slots. Never touch ACK, the sample cursor, or normal audio.
 g.ld(0,twin.SM.TDM_PAGE);c(12,1);i(0,0,'AND',12);g.lsh(0,0,11)
 c(12,twin.SM.TDM_RX+32);i(8,12,'+',0);g.seti(1,8);g.ldi(0,0,1)
 c(12,0xa54b44);g.lsh(1,0,-8);c(10,-8);e('COMP(R1,R12);');g.jump('EQ','match')
 c(10,0);c(11,0xffffff);i(1,0,'AND',11);e('COMP(R1,R12);');g.jump('NE','reject')
 g.place('match');c(15,65535);c(14,0xff0000);c(13,0xa50000);c(11,0)
 def unit(k):
  g.ldi(0,k,1);e('R0 = LSHIFT R0 BY R10;');i(1,0,'AND',14);i(1,1,'XOR',13);i(11,11,'OR',1);i(0,0,'AND',15)
 unit(1);c(12,4);e('COMP(R0,R12);');g.jump('GT','reject')
 g.ipass(9,0);c(12,0x1771);i(6,12,'+',9);g.ipass(7,6)
 c(12,3);e('R4 = R9 * R12 (SSI);')
 c(0,TMP);g.seti(4,0)
 g.ifz(4,'EQ',lambda:g.jump('','checksum'))
 # Each row begins at slot 10, crosses to slots 8/9 of the next row.
 g.place('row')
 for k in [2,3,4,5,6,7,16,17]:
  unit(k);g.ipass(12,6);e('R6 = R12 + R0, DM(I4,M6) = R0;');g.ipass(12,7);i(7,12,'+',6)
 c(12,64);i(8,8,'+',12);g.seti(1,8);e('R4 = R4 - 1;');g.jump('NE','row')
 g.place('checksum')
 for k,r in [(2,6),(3,7)]:
  unit(k);i(r,r,'AND',15);e(f'COMP(R0,R{r});');g.jump('NE','reject')
 g.ifz(11,'NE',lambda:g.jump('','reject'))
 # Validate the entire graph before publishing, including parallel groups.
 g.ifz(9,'EQ',lambda:g.jump('','publish'))
 c(2,0);c(3,0);g.ipass(4,9);c(8,TMP)
 g.place('validate');g.seti(1,8);g.ldi(0,0,1);g.ldi(1,1,1)
 g.ifz(0,'EQ',lambda:g.jump('','reject'));i(2,2,'OR',0)
 c(12,15);e('COMP(R1,R12);');g.jump('GT','reject')
 c(0,1);e('R0 = LSHIFT R0 BY R1;');i(5,3,'AND',0);g.jump('NE','reject')
 i(3,3,'OR',0);c(12,96);i(8,8,'+',12);e('R4 = R4 - 1;');g.jump('NE','validate')
 i(0,2,'AND',3);g.jump('NE','reject');g.place('publish')
 c(0,0);g.st(META+4,0);g.st(META,9)
 g.ifz(9,'EQ',lambda:g.jump('','finish'))
 c(0,TMP);g.seti(1,0);c(0,CACHE);g.seti(4,0)
 c(12,24);e('R8 = R9 * R12 (SSI);')
 e('LCNTR = R8, DO acceptend UNTIL LCE;')
 g.ldpost(0,1);g.raw('acceptend:');g.stpost(4,0);g.jump('','process')
 g.place('reject');g.ld(0,META+4);g.ld(9,META)
 g.ifz(9,'EQ',lambda:g.jump('','finish'))
 g.inc(0);g.st(META+4,0);c(12,48);e('COMP(R0,R12);');g.jump('LT','process')
 c(0,0);g.st(META,0);g.jump('','finish')
def kernel144():
 import chain145 as aux
 g=z.start('groups144')
 c=g.iconst;fc=g.fconst;f=g.fop;i=g.iop;e=g.e
 g.jump('','start');g.jump('','postfx');g.jump('','afterfilter');g.jump('','direct');g.jump('','next');g.jump('','filterbus');g.jump('','insert')
 g.place('start')
 for k in range(16):
  if k!=2:g.st(SAVE+4*k,k)
 for k in range(6):
  e(f'R2 = I{k};');g.st(SAVE+64+4*k,2)
 g.ld(2,META+36);g.inc(2);g.st(META+36,2)
 rx(g)
 g.place('process')
 c(12,0);g.st(META+8,12);g.st(META+12,12);c(9,STATE)
 g.place('sumgroup')
 g.seti(2,9);g.ld(0,META+12);c(12,96);e('R1 = R0 * R12 (SSI);');c(12,CACHE);i(1,12,'+',1);g.seti(0,1)
 g.ldi(8,0,0);g.sti(0,2,8)
 g.ldi(7,1,0);c(12,15);i(7,7,'AND',12);g.sti(1,2,7)
 g.lsh(7,7,8);c(12,MAIN);i(7,12,'+',7);g.sti(2,2,7)
 g.ld(0,META+8);i(0,0,'OR',8);g.st(META+8,0)
 # All input mixes precede all processing. A parallel return with the
 # same set of sources reuses the exact, still-unprocessed sum.
 g.ld(4,META+12);g.ifz(4,'EQ',lambda:g.jump('','firstsource'))
 c(6,STATE);g.place('seek')
 g.seti(3,6);g.ldi(1,0,3);e('COMP(R1,R8);');g.jump('EQ','repeat')
 c(12,256);i(6,12,'+',6);e('R4 = R4 - 1;');g.jump('NE','seek');g.jump('','firstsource')
 g.place('repeat');g.ldi(6,2,3);c(8,1);c(11,0);g.jump('','copy')
 g.place('firstsource');c(6,MAIN);c(11,0)
 g.place('scan');c(12,1);i(0,8,'AND',12);g.jump('EQ','advance')
 g.place('copy');g.seti(1,6);g.seti(4,7);g.ifz(11,'NE',lambda:g.jump('','add'))
 e('LCNTR = 64, DO copyend UNTIL LCE;')
 g.ldpost(0,1);g.raw('copyend:');g.stpost(4,0);c(11,1);g.jump('','advance')
 g.place('add')
 # Pipeline the next source load. Last iteration never reads past R31.
 g.ldpost(0,1)
 e('LCNTR = 63, DO addend UNTIL LCE;')
 g.ldi(1,0,4);e('F2 = F0 + F1, R0 = DM(I1,M6);');g.raw('addend:');g.stpost(4,2)
 g.ldi(1,0,4);f(2,0,'+',1);g.stpost(4,2)
 g.place('advance');c(12,256);i(6,12,'+',6);g.lsh(8,8,-1);g.ifz(8,'NE',lambda:g.jump('','scan'))
 g.ld(0,META+12);g.inc(0);g.st(META+12,0);g.ld(1,META);c(12,256);i(9,9,'+',12)
 e('COMP(R0,R1);');g.jump('LT','sumgroup')
 c(0,0);g.st(META+12,0);c(9,STATE)
 g.place('descriptor');g.seti(2,9);g.ldi(7,2,2)
 g.ld(0,META+12);c(12,96);e('R1 = R0 * R12 (SSI);');c(12,CACHE);i(1,12,'+',1);g.seti(0,1)
 # A new track or effect gets a clean detector and filter.
 g.ldi(0,10,0);g.ldi(1,1,2);g.lsh(1,1,8);i(1,1,'OR',0);g.inc(1)
 g.ldi(3,27,2);g.sti(27,2,1);g.ldi(4,62,2);g.ld(5,META+36);g.sti(62,2,5);g.inc(4)
 e('COMP(R4,R5);');g.jump('NE','fresh');e('COMP(R1,R3);');g.jump('EQ','same');g.place('fresh')
 c(0,0)
 for k in (7,8,19,22,23,24,25,26,29,30,40,41,55,56,57):g.sti(k,2,0)
 g.place('same')
 # Mid/side and pre-gain. LUT is the original BUS transfer divided by its
 # old per-voice compensation. Explicit unity avoids a rounding error.
 g.ldi(0,2,0);c(12,127);i(0,0,'AND',12);c(12,64);e('COMP(R0,R12);');g.jump('EQ','unity');g.lsh(0,0,5);c(12,0x200ea000);i(0,12,'+',0);g.seti(1,0);g.ldi(6,7,1)
 fc(12,.5/5.345);f(6,6,'*',12);g.jump('','width');g.place('unity');fc(6,.5);g.place('width')
 g.ldi(8,3,0);c(12,127);i(8,8,'AND',12);c(12,-6);g.float_(8,8,12);f(8,8,'*',6)
 g.ldi(11,7,2);g.ldi(13,8,2)
 fc(12,.5);e('COMP(F6,F12);');g.jump('NE','tone');e('COMP(F8,F12);');g.jump('NE','tone')
 g.jump('','direct')
 g.place('tone');g.seti(1,7);g.seti(4,7)
 e('LCNTR = 32, DO toneend UNTIL LCE;')
 g.ldi(1,32,1);g.ldpost(0,1);f(2,0,'+',1);f(3,0,'-',1)
 f(2,2,'*',6);f(3,3,'*',8);f(0,2,'+',3);f(1,2,'-',3)
 g.sti(32,4,1);g.raw('toneend:');g.stpost(4,0)
 g.place('direct');aux.sides(g,False)
 g.place('filterbus');g.ldi(0,6,0)
 c(12,8);e('COMP(R0,R12);');g.jump('LT','ordinary')
 c(12,10);e('COMP(R0,R12);');g.jump_abs('LE',sw(0x200a8640),'stereo FLTR')
 g.jump('','afterfilter')
 g.place('ordinary')
 g.ifz(0,'NE',lambda:g.jump_abs('',sw(aux.STD),'filter'))
 g.ldi(1,7,0);c(12,127);e('COMP(R1,R12);');g.jump_abs('NE',sw(aux.STD),'filter')
 g.ldi(1,22,0);g.ldi(3,8,0);i(1,1,'OR',3);g.jump_abs('NE',sw(aux.STD),'filter')
 g.place('afterfilter');aux.sides(g,True)
 g.place('insert');c(12,127)
 for k in range(8):
  g.ldi(0,11+k,0);i(0,0,'AND',12);g.sti(11+k,2,0)
 g.ldi(0,10,0);g.sti(28,2,0);g.ldi(1,11,0);g.sti(31,2,1)
 for k in (0,5):
  c(12,k);e('COMP(R0,R12);');g.jump('EQ','level')
 c(12,8);e('COMP(R0,R12);');g.jump('EQ','comp');g.jump('GT','level')
 g.st(META+20,9);e('R0 = I0;');g.st(META+24,0);g.jump_abs('',sw(EXT),'insert')
 g.place('postfx');g.ld(9,META+20);g.seti(2,9);g.ld(0,META+24);g.seti(0,0);g.jump('','level')
 g.place('comp');g.ldi(8,18,2);g.ifz(8,'EQ',lambda:g.jump('','level'))
 c(12,0);g.float_(8,8,12);fc(12,1/127);f(8,8,'*',12);g.sti(19,2,8)
 g.seti(4,7);c(12,128);i(0,12,'+',7);g.seti(3,0);c(0,1);g.sti(40,2,0)
 src=(ref/'comp143.src').read_text()
 for ln in src[src.index('.GLOBAL solo.'):src.index('      DM(41, I2)')].splitlines():g.raw(ln)
 g.ldi(8,19,2);g.ldi(0,2,2);g.seti(1,0);g.seti(4,0);c(12,128);i(0,12,'+',0);g.seti(3,0);g.seti(5,0);fc(15,1);fc(4,4)
 e('LCNTR = 32, DO gainend UNTIL LCE;')
 e('F1 = F7 - F6, R2 = DM(I3,M6);');e('F1 = F1 * F10, R5 = DM(I1,M6);');f(6,6,'+',1);f(3,15,'-',6)
 f(11,11,'+',13);f(3,3,'*',11)
 for k in [2,5]:
  if k==2:f(0,3,'*',k)
  else:e('F0 = F3 * F5, DM(I5,M6) = R2;')
  f(0,0,'-',k);f(0,0,'*',8);f(k,0,'+',k);e(f'F{k} = CLIP F{k} BY F4;')
 g.raw('gainend:');g.stpost(4,5)
 g.sti(22,2,6);g.sti(25,2,11)
 for ln in src[src.index('      F0 = F6 * F8;',src.index('      DM(25, I2)')):src.index('      R10 = LSHIFT R9 BY 1;',src.index('      DM(25, I2)'))].splitlines():g.raw(ln)
 g.ldi(5,1,2);g.lsh(5,5,2);c(12,GR);i(5,12,'+',5);g.seti(1,5);g.ldi(0,0,1);i(6,6,'MAX',0);g.sti(0,1,6)
 g.place('level')
 aux.output(g)
 g.place('next');g.ld(0,META+12);g.inc(0);g.st(META+12,0);g.ld(1,META);c(12,256);i(9,9,'+',12)
 e('COMP(R0,R1);');g.jump('LT','descriptor')
 g.ld(8,META+8);c(6,MAIN);c(11,0);c(0,META+128);g.seti(5,0);c(10,0x7fffffff)
 g.place('consume');c(12,1);i(0,8,'AND',12);g.jump('EQ','skipzero')
 g.seti(4,6);g.seti(1,6);c(0,0);g.ldpost(1,1)
 e('LCNTR = 63, DO zeroend UNTIL LCE;')
 i(1,1,'AND',10);e('R0 = MAX(R0,R1), R1 = DM(I1,M6);');g.raw('zeroend:');g.stpost(4,11)
 i(1,1,'AND',10);e('R0 = MAX(R0,R1), DM(I4,M6) = R11;');g.sti(0,5,0)
 g.place('skipzero');g.ldpost(0,5);c(12,256);i(6,12,'+',6);g.lsh(8,8,-1);g.ifz(8,'NE',lambda:g.jump('','consume'))
 g.place('finish')
 for k in range(6):g.ld(2,SAVE+64+4*k);g.seti(k,2)
 for k in range(16):
  if k!=2:g.ld(k,SAVE+4*k)
 g.ld(2,0x257980);g.jump_abs('',SITE+3,'continue stock mix')
 return loc.asm(g,'groups144',CODE)
def effects144():
 # Share existing entry points. Delay memory is disjoint from the voice rings.
 import tape104
 g=z.start('returnfx144')
 c=g.iconst;fc=g.fconst;e=g.e;f=g.fop;i=g.iop
 g.jump('','start');g.jump('','sharedreturn')
 g.place('sharedreturn');g.ld(9,flag);g.ifz(9,'NE',lambda:g.jump('','endfx'))
 g.ld(9,loc.df.SAVE+52);g.jump_abs('',FEND+3,'voice')
 g.place('start');c(0,1);g.st(flag,0);c(0,0);g.st(META+28,0)
 g.place('channel')
 g.ld(9,META+12);g.lsh(9,9,1);g.ld(1,META+28);i(9,9,'+',1)
 g.lsh(0,9,8);c(12,STAGE);i(0,12,'+',0);g.seti(2,0)
 g.ld(0,META+20);g.seti(3,0);g.ldi(7,2,3);g.lsh(1,1,7);g.ipass(12,7);i(7,12,'+',1)
 g.seti(4,7);g.seti(5,7)
 g.ldi(0,27,3);g.ldi(1,60,2);g.sti(60,2,0)
 e('COMP(R0,R1);');g.jump('NE','reset')
 g.ld(0,META+36);g.ldi(1,61,2);g.inc(1);e('COMP(R0,R1);');g.jump('EQ','keep')
 g.place('reset')
 e('I1 = I2;');c(0,0);e('LCNTR = 56, DO resetend UNTIL LCE;')
 g.raw('resetend:');g.stpost(1,0)
 c(12,0x1dc25101);i(0,12,'+',9);g.sti(29,2,0)
 g.place('keep');g.ld(0,META+36);g.sti(61,2,0)
 g.ldi(7,28,3);c(12,1);e('COMP(R7,R12);');g.jump('EQ','shift')
 for k in range(11,19):g.ldi(0,k,3);g.sti(k,2,0)
 g.ldi(0,31,3);c(12,255);i(0,0,'AND',12);g.sti(11,2,0)
 g.lsh(0,9,18);c(12,0x85000000);i(0,12,'+',0);g.sti(30,2,0)
 g.ldi(4,18,2);g.ifz(4,'EQ',lambda:g.jump('','off'))
 c(12,0);g.float_(4,4,12);fc(12,1/127);f(4,4,'*',12);g.sti(20,2,4)
 g.ldi(8,19,2);f(14,4,'-',8);fc(12,1/32);f(14,14,'*',12);g.sti(21,2,14)
 for k,a in [(4,0x200a8000),(6,0x2009c400),(7,0x2009d400)]:
  c(12,k);e('COMP(R7,R12);');g.jump_abs('EQ',sw(a),'reuse insert')
 c(12,2);e('COMP(R7,R12);');g.jump('EQ','tape');g.jump('','capture')
 g.place('off');c(0,0);g.sti(60,2,0);g.jump('','side')
 g.place('shift');g.ldi(1,31,3);c(12,127);i(2,1,'AND',12);g.lsh(4,1,-8);i(4,4,'AND',12);g.ldi(11,15,2)
 for n in (63,127):
  c(12,n);e('COMP(R2,R12);');g.jump('EQ','off')
 src=inspect.getsource(loc.df.kernel);a=src.index(' import opt102')
 ex={'AP':loc.df.AP,'SAVE':STAGE+2048,'TAB':loc.df.TAB}
 exec('def shift(g,e,f):\n'+src[a:src.index(" g.jump('','next')",a)],ex)
 ex['shift'](g,e,f);g.jump('','side')
 src=inspect.getsource(loc.fx.extra)
 ex=dict(loc.fx.__dict__)
 exec('def history(g):\n'+src[src.index(' e=g.e;'):src.index(' # Entry')]+src[src.index(" g.place('tape')"):src.index(" g.place('endfx')")],ex)
 history=tape104.HISTORY
 try:
  tape104.HISTORY=0x85200000
  ex['history'](g)
 finally:tape104.HISTORY=history
 g.place('endfx');g.ldi(0,20,2);g.sti(19,2,0)
 g.place('side');g.ld(0,META+28);g.inc(0);g.st(META+28,0)
 c(12,2);e('COMP(R0,R12);');g.jump('LT','channel')
 c(0,0);g.st(flag,0);g.jump_abs('',sw(CODE)+3,'level')
 return loc.asm(g,'returnfx144',EXT)

def fast144(addr):
 # Two independent reductions skip the 16-way dispatcher for a dry kit.
 # The falling edge still runs it once to invalidate all insert histories.
 g=z.start('fast144');c=g.iconst;i=g.iop
 c(0,0);c(1,0)
 for k in range(16):
  a=0x25c48c+298+146*k;r=(a&2)>>1
  g.ld(2,a&~3);i(r,r,'OR',2)
 c(12,65535);i(0,0,'AND',12);g.lsh(1,1,-16);i(0,0,'OR',1)
 g.ld(1,META+32);g.st(META+32,0);i(0,0,'OR',1)
 g.jump_abs('NE',sw(loc.fx.BASE),'voice inserts');g.jump_abs('',z.FILTER,'no insert')
 return loc.asm(g,'fast144',addr)

def image144():
 def pad(bb):return bb+bytes((-len(bb))%32)
 code=kernel144();ext=effects144();fast=CODE+len(pad(code));dry=fast144(fast)
 data=bytearray(base)
 for a,expected,to in [(D.sw_to_load(SITE),code[-12:-6],CODE),(D.l2_sw_to_load(FEND),inst(0x1009,loc.df.SAVE+52),EXT+6),(loc.df.BASE,jump(sw(loc.fx.BASE)),fast)]:
  assert bs.read_span(data,a,6)==expected,(hex(a),bs.read_span(data,a,6).hex(),expected.hex())
  bs.write_span(data,a,jump(sw(to)))
 import optimize144
 import filter144
 import chain145
 extra=optimize144.fold(data)+filter144.filters144()+chain145.build(data)
 for addr,blk,lim in [(CODE,pad(code)+pad(dry),5248),(EXT,pad(ext),8864),(STATE,2304,2304),(STAGE,2560,2816)]:
  n=blk if isinstance(blk,int) else len(blk)
  print(hex(addr),n,lim,flush=True);assert n<=lim and not (n|addr)&31
  for h in bs.walk(base).blocks:
   assert h.target>=addr+n or h.target+h.count<=addr
  extra+=bs.block(addr,flags=bs.FLAG_FILL,count=n) if isinstance(blk,int) else bs.block(addr,blk)
 import tune145
 tune145.pink(data);extra+=tune145.meter(data)
 updated=optimize144.acid(data)
 rebuild=bytearray()
 for h in bs.walk(data).blocks:
  if h.target==0x2009ec00:
   assert h.count==3936
   rebuild+=bs.block(h.target,pad(updated))
  else:rebuild+=data[h.offset:h.end]
 out=D._finish(bytearray(bs.insert_before_final(bytes(rebuild),extra)))
 print('DSP',len(out),hashlib.sha256(out).hexdigest(),flush=True)
 assert len(out)<1048576
 (p/('proto144.bin' if 'test' in sys.argv else 'final7.bin')).write_bytes(out)
if __name__=='__main__':image144()
