from dsp135 import *
from kernel import p
import inspect,math
SP=0x200e9580
def control():
 src=inspect.getsource(z.control).replace(' def header():',''' # Low 7 bits = spread. Bit 8 always belongs to the native double buffer.
 def spread():
  p.lsh(1,0,-8);masked(1,1,14)
  p.lsh(2,0,-7);masked(2,2,1);p.iop(1,1,'OR',2)
  # 4400 is already used by DIFF. Voice 4 uses 0080 instead.
  masked(2,0,0x4000);p.ifz(2,'EQ',lambda:p.iconst(1,4))
  p.lsh(1,1,4);p.iconst(12,SP);p.iop(1,12,'+',1);p.seti(1,1)
  masked(2,0,127);p.iconst(12,-7);p.float_(2,2,12);p.sti(0,1,2)
  p.iconst(1,1);p.st(SP+256,1)
  clean();p.jump('',done)
 masked(1,0,0xfe80);p.iconst(12,0x0080);p.if_(1,'EQ',12,spread,kind='i')
 p.iconst(12,0x4400);p.e('COMP(R1,R12);');p.jump('EQ','legacy140')
 masked(1,0,0xf000);p.iconst(12,0x4000);p.if_(1,'EQ',12,spread,kind='i')
 p.place('legacy140')
 def header():''')
 d=dict(vars(z),SP=SP)
 exec(src,d)
 return d['control']()
def sidehead():
 g=z.start('side')
 for offset in (0,8):
  g.ld(0,MAP+offset);g.st(MAP+offset+4,0);g.iconst(0,0);g.st(MAP+offset,0)
 g.st(MAP+144,0) # HW138 per-block stereo BUS cache epoch
 g.ld(0,SP+256);g.ifz(0,'NE',lambda:g.jump_abs('',sw(SIDE+512),'stereo spread'))
 g.e('I5 = 0x002578b8;');g.jump_abs('',0x1c1f9f,'resume')
 return loc.asm(g,'side',SIDE)
def spread():
 g=z.start('base140');c=g.iconst;f=g.fop;i=g.iop;fc=g.fconst
 save=(4,5,6,7,8,9,10,11,13)
 for r in save:g.st(SP+288+4*r,r)
 c(8,0);c(0,0);g.st(SP+256,0)
 g.place('scan140')
 g.lsh(0,8,4);c(12,SP);i(0,12,'+',0);g.seti(2,0)
 g.ldi(4,0,2);g.ldi(5,1,2);i(0,4,'OR',5);g.jump('EQ','next140')
 g.st(SP+256,0);g.sti(1,2,4)
 P.t146(g,10,8);P.half(g,6,168+2*76,10);P.half(g,7,168+2*77,10)
 # One complementary shelf pair, common pivot between BASE and WIDTH.
 g.lsh(7,7,-1);g.e('R12 = PASS R6;');i(6,12,'+',7);g.lsh(6,6,-9);c(12,63);i(6,6,'MIN',12)
 g.lsh(6,6,2);c(12,SP+384);i(6,12,'+',6);g.seti(1,6);g.ldi(7,0,1)
 g.lsh(1,8,8);c(12,0x257ee8);i(1,12,'+',1);g.seti(1,1);g.seti(4,1)
 g.ldi(9,2,2);g.ldi(10,3,2)
 f(4,4,'-',5);fc(12,0.72/32);f(4,4,'*',12);fc(12,0.72);f(5,5,'*',12)
 g.e('LCNTR = 32, DO end140 UNTIL LCE;')
 g.ldi(1,32,1);g.ldpost(0,1)
 f(2,0,'-',9);f(3,1,'-',10)
 f(2,2,'*',7);f(3,3,'*',7)
 f(9,9,'+',2);f(10,10,'+',3)
 f(2,9,'+',9);f(3,10,'+',10)
 f(2,2,'-',0);f(3,3,'-',1)
 f(5,5,'+',4);f(2,2,'*',5);f(3,3,'*',5)
 f(0,0,'+',2);f(1,1,'-',3)
 g.sti(32,4,1);g.raw('end140:');g.stpost(4,0)
 g.ldi(0,0,2);g.ifz(0,'EQ',lambda:(c(9,0),c(10,0)))
 g.sti(2,2,9);g.sti(3,2,10)
 g.place('next140');g.inc(8);c(12,16);g.e('COMP(R8,R12);');g.jump('LT','scan140')
 for r in save:g.ld(r,SP+288+4*r)
 g.e('I5 = 0x002578b8;');g.jump_abs('',0x1c1f9f,'resume')
 return loc.asm(g,'base140',SIDE+512)
def insert140(fw):
 loc.p=p
 a,b,head=control(),spread(),sidehead()
 print('control',len(a),'spread',len(b),'head',len(head))
 assert len(a)<=2048 and len(b)<=1280 and len(head)<=256
 old=z.control()
 assert bs.read_span(fw,z.BASE,len(old))==old
 dst=bytearray();seen=[]
 for h in bs.walk(fw).blocks:
  if h.target==z.BASE:
   dst+=bs.block(z.BASE,pad(a));seen.append(1)
  elif h.target==z.BASE+len(old):
   assert h.count==2048-len(old) and h.flags&bs.FLAG_FILL
   dst+=bs.block(z.BASE+len(pad(a)),flags=bs.FLAG_FILL,count=2048-len(pad(a)));seen.append(2)
  elif h.target==SIDE:
   table=b''.join(struct.pack('<f',1-math.exp(-math.tau*(52*2**(k/8))/48000)) for k in range(64))
   dst+=bs.block(SP,flags=bs.FLAG_FILL,count=384)+bs.block(SP+384,table)
   prev=bs.read_span(fw,SIDE,h.count)
   dst+=bs.block(SIDE,pad(head.ljust(256,b'\0')+prev[256:].ljust(256,b'\0')+b));seen.append(3)
  else:
   assert h.target+h.count<=SP or h.target>=SIDE+1792
   dst+=fw[h.offset:h.end]
 assert sorted(seen)==[1,2,3]
 return dst
