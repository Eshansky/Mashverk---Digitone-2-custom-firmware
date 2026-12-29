"""Extend only the signed-off BUS and insert dispatcher. Preserve the old FX ABI."""
from dsp135 import *
import inspect,math,disp116 as dp,hashlib
lab=Path(__file__).resolve().parent
loc.p=lab
fw=(lab.parent/'wt137r/final7.bin').read_bytes()
assert hashlib.sha256(fw).hexdigest()=='6486fc2aec2ea3d57ac405222e3af53d0d518dfdba31752088769a3f0569a0e8'
COMP=0x2009c800
LUT=0x200ea000
ACC=0x200eb000
FOLD=0x2009c400
DUB=0x2009d400
def dispatch():
 # Confirm original native dispatcher before replacing two instructions:
 # a conditional on payload bit 7 for tags 5 and 6, and the 5xxx branch.
 folder=lab.parent/'opt124d'
 s=(folder/'inserts124.py').read_text()
 s=s[s.index('def dispatcher(base):'):s.index('  exec(src,fx.__dict__);updated=df.kernel()')]
 s=s.replace('  exec(src,fx.__dict__);orig=df.kernel()','').replace('  assert bs.read_span(base,fx.BASE,len(orig))==orig','')
 exec(s+"""  return src
 finally:fx.extra=old
""",globals())
 src=dispatcher(fw)
 orig=fx.extra
 try:
  exec(src,fx.__dict__)
  a=df.kernel()
  sig=inst(0x1009,df.SAVE+52)
  end=sw(fx.BASE+a.index(sig))
  old=bs.read_span(fw,fx.BASE,len(a))
  print('dispatcher',len(a),hex(end),sum(i!=j for i,j in zip(a,old)))
  assert a==old
  src=src.replace("g.if_(0,'EQ',12,lambda:mask(3,1,0xf180)","g.if_(0,'LE',12,lambda:mask(3,1,0xf180)").replace(str(sw(dp.FX)),str(sw(COMP)))
  exec(src,fx.__dict__)
  b=df.kernel()
  assert len(b)==len(a) and b.index(sig)==a.index(sig) and 2<=sum(i!=j for i,j in zip(a,b))<=6
  return pad(b),end
 finally:fx.extra=orig
disp,end=dispatch()
src=(lab.parent/'wt135/dsp135.py').read_text()
start=src[src.index('def bus():'):src.index(' g.lsh(6,6,8);c(12,0x259f68)')]
start=start.replace(' frame48.fetch(g,43);', ''' frame48.fetch(g,35);c(12,0x4752);g.e('COMP(R4,R12);');g.jump('NE','simple')
 frame48.fetch(g,33);g.lsh(4,4,-8);c(12,127);i(4,4,'AND',12);g.lsh(4,4,5)
 c(12,LUT);i(4,12,'+',4);g.seti(4,4);g.ldi(4,7,4);g.st(MAP+152,4)
 frame48.fetch(g,34);g.jump('','extra')
 g.place('simple');fc(4,5.345);g.st(MAP+152,4);c(4,0)
 g.place('extra');g.st(MAP+148,4)
 frame48.fetch(g,40);g.lsh(10,4,-14);c(12,1);i(10,10,'AND',12)
 frame48.fetch(g,43);''')
tail=src[src.index(" g.jump_abs('',0xbe12bf,'normal output')"):src.index('def side():')]
text=(lab/'dsp136.py').read_text()
stereo=text.split('stereo="""')[1].split('"""')[0]
extra="""
 # R5=bus track, R3=voice bit. Exclude old BUS returns. Cache one stereo
 # block per destination in the retired mono delay, valid for this IRQ only.
 g.ld(7,MAP+148);g.ifz(7,'EQ',lambda:g.jump('','single'))
 c(12,1);g.e('R2 = LSHIFT R12 BY R5;')
 g.ld(0,MAP+4);i(0,0,'OR',2);c(12,65535);i(0,0,'XOR',12);i(7,7,'AND',0)
 g.lsh(8,5,8);c(12,ACC);i(8,12,'+',8)
 g.ld(4,MAP+144);i(0,4,'AND',2);g.jump('NE','cached')
 i(4,4,'OR',2);g.st(MAP+144,4)
 g.seti(4,8);g.e('LCNTR = 64, DO copybase UNTIL LCE;')
 g.ldpost(0,1);g.raw('copybase:');g.stpost(4,0)
 c(6,0x258f68)
 g.place('findsrc');g.ifz(7,'EQ',lambda:g.jump('','cached'))
 c(12,1);i(0,7,'AND',12);g.jump('EQ','nextsrc')
 g.seti(1,6);g.seti(4,8)
 g.e('LCNTR = 64, DO addend UNTIL LCE;')
 g.ldpost(0,1);g.ldi(1,0,4);f(0,0,'+',1);g.raw('addend:');g.stpost(4,0)
 g.place('nextsrc');c(12,256);i(6,12,'+',6);g.lsh(7,7,-1);g.jump('','findsrc')
 g.place('cached');g.seti(1,8)
 g.place('single')
"""
stereo=stereo.replace(' g.lsh(8,9,2);',extra+' g.lsh(8,9,2);')
# Input gain is smoothed per lane, including non-contiguous pairs.
# I4 still points to MAP+16+4*voice at this point.
stereo=stereo.replace('fc(7,5.345)',"""g.ld(11,MAP+152);g.ldi(7,36,4);g.sti(36,4,11)
 g.ld(2,MAP+12);i(2,2,'AND',3);g.e('IF EQ R7 = PASS R11;')
 f(11,11,'-',7);fc(12,1/32);f(11,11,'*',12)""").replace("f(0,0,'*',7)", "f(7,7,'+',11);f(0,0,'*',7)")
exec(start+stereo+tail)
s=text[text.index('def stereo_end():'):text.index('dst=bytearray()')]
exec(s.replace(" g.e('I5", " g.st(MAP+144,0)\n g.e('I5"))
newbus=pad(bus())
newside=pad(stereo_end())
print('BUS',len(newbus),'side',len(newside))
assert len(newbus)<SIDE-BUS and len(newside)<256
def table():
 def row(n):
  x=n/127
  return struct.pack('<8f', (48*x-48)/6.020599913,1-1/(1+.1*round(60*x)),1-math.exp(-1/(9.6*500**x)),
    1-math.exp(-1/(960*60**x)),1-math.exp(-math.tau*25*20**x/48000) if n else 0,
    36*x/6.020599913,10**(.9*x),5.345*10**((n-64)*(24/64 if n<64 else 12/63)/20))
 return b''.join(row(n) for n in range(128))
def compressor():
 g=z.start('comp138');e=g.e;c=g.iconst;fc=g.fconst;i=g.iop;f=g.fop
 def r(n,j):g.ldi(n,j,2)
 def w(j,n):g.sti(j,2,n)
 def mask(a,b,v):c(12,v);i(a,b,'AND',12)
 def lut(n,k):
  r(0,11+k);g.lsh(0,0,5);c(12,LUT);i(0,12,'+',0);g.seti(1,0);g.ldi(n,k,1)
 r(0,0);mask(0,0,128);g.jump_abs('EQ',sw(dp.FX),'Disperser')
 # Physical BUS pair marker, never a free pointer. Process in dispatcher
 # order (0 to 15). Second lane replays the same gain trajectory, exactly.
 c(0,0);w(40,0)
 P.t146(g,10,9);P.half(g,6,168+2*36,10)
 mask(0,6,0xfff0);c(12,0xda40);e('COMP(R0,R12);');g.jump('NE','solo')
 mask(6,6,15);e('COMP(R6,R9);');g.jump('EQ','solo');g.jump('GT','first')
 g.lsh(0,6,8);c(12,fx.STATE);i(0,12,'+',0);g.seti(3,0)
 g.ldi(0,40,3);c(12,1);i(1,12,'+',9);e('COMP(R0,R1);');g.jump('NE','solo')
 # Verify the paired lane is a live COMP with the very same packet ID.
 g.ldi(0,0,3);r(1,0);e('COMP(R0,R1);');g.jump('NE','solo')
 for j,n in enumerate([6,7,10,11,13]):g.ldi(n,41+j,3)
 g.jump('','audio')
 g.place('first')
 g.lsh(0,6,2);c(12,z.P.BUFFERS);i(0,12,'+',0);g.seti(1,0);g.ldi(0,0,1)
 g.ifz(0,'EQ',lambda:g.jump('','solo'))
 g.seti(3,0);c(12,1);i(0,12,'+',6);w(40,0)
 g.place('solo')
 # Per-block peak, optional one-pole HP only on detector. Read, never
 # alter, the post-filter input of the paired channel.
 lut(4,4);c(6,0);e('R0 = I4;');g.seti(1,0)
 for j,idx in enumerate([1,3]):
  if j:
   r(0,40);g.ifz(0,'EQ',lambda:g.jump('','detected'))
  r(2,23+j);g.ifz(4,'EQ',lambda:c(2,0))
  e(f'LCNTR = 32, DO peak{j} UNTIL LCE;')
  g.ldpost(5,idx);mask(0,5,0x7f800000);e('COMP(R0,R12);');e('IF EQ R5 = R5 - R5;')
  f(3,5,'-',2);f(0,3,'*',4);f(2,2,'+',0);e('F3 = ABS F3;')
  g.raw(f'peak{j}:');f(6,6,'MAX',3)
  w(23+j,2)
 g.place('detected')
 # Convert peak to octaves with a quadratic mantissa correction.
 fc(12,1/4096);f(6,6,'MAX',12);c(12,0x3f800000);i(6,6,'-',12)
 def correction(n):
  mask(2,n,0x7fffff);c(12,-23);g.float_(2,2,12)
  fc(12,1);f(3,12,'-',2);f(3,2,'*',3);fc(12,.344);f(3,3,'*',12)
 correction(6);c(12,-23);g.float_(6,6,12);f(6,6,'+',3)
 lut(1,0);f(6,6,'-',1);c(12,0);f(6,6,'MAX',12)
 lut(1,1);f(6,6,'*',1);lut(1,5);f(6,6,'MIN',1)
 # Exponential back to linear gain reduction. Preserve exact unity.
 c(12,23);g.fix_by(1,6,12);correction(1);f(6,6,'+',3)
 c(12,23);g.fix_by(1,6,12);c(12,0x3f800000);i(1,12,'-',1)
 fc(12,1);f(7,12,'-',1);r(6,22)
 lut(10,2);lut(1,3);e('COMP(F7,F6);');e('IF LT R10 = PASS R1;')
 lut(13,6);r(11,25);g.ifz(11,'EQ',lambda:fc(11,1))
 f(13,13,'-',11);fc(12,1/32);f(13,13,'*',12)
 for j,n in enumerate([6,7,10,11,13]):w(41+j,n)
 g.place('audio');r(14,21);r(8,19);fc(15,1);fc(4,4)
 e('LCNTR = 32, DO gainend UNTIL LCE;')
 import opt101
 opt101.audio(g)
 f(1,7,'-',6);f(1,1,'*',10);f(6,6,'+',1);f(3,15,'-',6)
 f(11,11,'+',13);f(3,3,'*',11);f(3,3,'*',5)
 f(8,8,'+',14);f(3,3,'-',5);f(3,3,'*',8);f(3,3,'+',5)
 e('F3 = CLIP F3 BY F4;')
 g.raw('gainend:');g.stpost(5,3)
 w(22,6);w(25,11)
 g.jump_abs('',end,'fxreturn')
 return pad(loc.asm(g,'comp138',COMP))
comp=compressor()
print('COMP',len(comp),'bytes')
assert COMP+len(comp)<=DUB
dst=bytearray()
changed={BUS:newbus,SIDE:newside.ljust(256,b'\0')+bs.read_span(fw,SIDE+256,224),fx.BASE:disp}
for h in bs.walk(fw).blocks:
 t=h.target
 assert t>=COMP+len(comp) or t+h.count<=COMP
 if t in changed:
  data=changed.pop(t)
  if t==fx.BASE:assert len(data)==h.count
  dst+=bs.block(t,data)
 elif t==MAP:
  assert h.count==0x2100 and h.flags==bs.FLAG_FILL and not h.argument
  dst+=bs.block(COMP,comp)+bs.block(t,flags=bs.FLAG_FILL,count=256)+bs.block(LUT,table())+bs.block(ACC,flags=bs.FLAG_FILL,count=4096)
 else:dst+=fw[h.offset:h.end]
assert not changed
out=D._finish(dst)
assert bs.read_span(out,COMP,len(comp))==comp and bs.read_span(out,LUT,4096)==table()
assert bs.read_span(out,BUS,len(newbus))==newbus
print('DSP138',len(out),hashlib.sha256(out).hexdigest())
(lab/'final7.bin').write_bytes(out)
