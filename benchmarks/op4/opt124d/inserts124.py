"""HW124 private effects. I2 is 64 words, I4 / I5 read and write one voice.
Words 19..21 hold the shared wet ramp. The type change clears 22..51.
Reverse and Dub are mutually exclusive and share the same 64k ring per voice.
"""
from audit import *
import loc115,disp116 as dp
from loc115 import df,fx,inst,sw,assemble,z
import inspect,math,struct
loc115.p=Path(__file__).resolve().parent
FOLD=0x2009c400
DUB=FOLD+0x1000
TABLE=DUB+0x1000
FILTER=TABLE+0x800
FTAB=0x200e7400
# Exponential corner and envelope times. All rates at 48 kHz.
def table():
 def coef(h):return 1-math.exp(-math.tau*h/48000)
 return b''.join(struct.pack('<4f',coef(15*160**(i/127)),coef(120*160**(i/127)),
            1-math.exp(-1/(240*180**(i/127))),1-math.exp(-1/(24*180**(i/127))))for i in range(128))
def effect(dub,end):
 name='dub123' if dub else 'fold123'
 g=z.start(name);e=g.e;f=g.fop;i=g.iop;c=g.iconst;fc=g.fconst
 def r(n,j):g.ldi(n,j,2)
 def w(j,n):g.sti(j,2,n)
 def cn(n,op,v):fc(12,v);f(n,n,op,12)
 def bit(n,v):c(12,v);i(n,n,'AND',12)
 def scale(n,k,x=1,b=0):
  r(n,k+11);c(12,0);g.float_(n,n,12);cn(n,'*',x/127)
  if b:cn(n,'+',b)
 def lut(n,k,off):
  r(0,11+k);g.lsh(0,0,4);c(12,TABLE);i(0,12,'+',0);g.seti(1,0);g.ldi(n,off,1)
 def limit(n,b=1):fc(12,b);e(f'F{n} = CLIP F{n} BY F12;')
 def begin():
  import opt101
  opt101.audio(g)
  fc(0,4);e('F5 = CLIP F5 BY F0;')
 def mix(n,endlabel):
  # Update the shared per-sample wet ramp.
  f(8,8,'+',7)
  if dub:
   fc(2,.48);f(2,5,'*',2);f(n,n,'-',2)
  else:f(n,n,'-',5)
  f(n,n,'*',8);f(n,n,'+',5)
  if dub:e(f'F{n} = CLIP F{n} BY F0;')
  else:limit(n,4)
  g.raw(endlabel+':');g.stpost(5,n)
 def magnitude(out,n):
  e(f'F{out} = ABS F{n};')
 if not dub:
  scale(1,0);f(1,1,'*',1);cn(1,'*',27);cn(1,'+',1);w(31,1)
  scale(1,1,1.5,-96/127);w(32,1)
  scale(1,2,.5);w(33,1)
  lut(1,3,1);w(34,1)
  lut(1,4,0);r(0,15);g.ifz(0,'EQ',lambda:c(1,0));w(35,1)
  scale(1,5,36,-2304/127);w(36,1)
  lut(1,6,2);w(37,1)
  r(8,19);r(10,22);r(11,23);r(13,24);r(14,25)
  # Constant cubic bias, coefficients and ramp belong to the whole block.
  r(3,32);r(4,33);f(2,3,'*',3);cn(2,'-',1);f(2,2,'*',4);f(2,2,'*',3);f(6,3,'-',2)
  r(7,21);r(9,35);r(15,34)
  def foldsample():
   begin()
   # One pole pre highpass, restitution of the dry input at HP zero.
   f(2,5,'-',10);f(2,2,'*',9);f(10,10,'+',2)
   g.ifz(9,'EQ',lambda:c(10,0));f(2,5,'-',10)
   magnitude(3,2);f(3,3,'-',11);r(1,37)
   fc(12,0);g.if_(3,'GT',12,lambda:fc(1,.015));f(3,3,'*',1);f(11,11,'+',3)
   r(1,36);f(3,11,'*',1);r(1,31);f(3,3,'+',1);cn(3,'MAX',1);cn(3,'MIN',32)
   f(2,2,'*',3);r(3,32);f(2,2,'+',3)
   # Bounded triangle modulo. Offset keeps TRUNC positive for the entire range.
   cn(2,'*',.25);cn(2,'+',72.25);g.trunc(0,2);c(12,0);g.float_(1,0,12)
   f(2,2,'-',1);cn(2,'-',.5);magnitude(1,2);cn(1,'*',-4);cn(1,'+',1)
   # Cubic soft corners, remove the static symmetry bias before the DC blocker.
   f(2,1,'*',1);cn(2,'-',1);f(2,2,'*',4);f(2,2,'*',1);f(1,1,'-',2)
   f(1,1,'-',6)
   f(1,1,'-',13);fc(2,.0032);f(2,2,'*',1);f(13,13,'+',2)
   f(1,1,'-',14);f(1,1,'*',15);f(14,14,'+',1)
   fc(2,.46);f(1,14,'*',2);mix(1,'foldend')
  e('LCNTR = 32, DO foldend UNTIL LCE;');foldsample()
  for n,k in [(10,22),(11,23),(13,24),(14,25)]:w(k,n)
 else:
  # CF sends delay in groups of four samples. No stale DDR read while priming.
  r(1,11);r(0,15);g.lsh(0,0,7);i(1,0,'OR',1);g.lsh(1,1,2)
  c(12,48);i(1,1,'MAX',12);w(31,1)
  r(0,24);g.ifz(0,'EQ',lambda:w(24,1))
  scale(1,1,.965);w(32,1);lut(1,2,0);w(33,1);lut(1,3,1);w(34,1)
  scale(1,5,5);w(35,1);scale(1,6,5);w(36,1)
  r(8,19);r(10,22);r(11,23);r(13,25);r(14,26);r(15,27)
  r(7,21);r(9,30);r(4,31);r(0,24)
  # Ring writes and the initial cursor are always block-aligned. The
  # shortest tap is 48 samples, so neither head can read this block's writes.
  # Stream valid spans directly. Stage only a wrap or a not-yet-valid span.
  # I0/I1/I3 are all restored by the insert dispatcher's common exit.
  bit(10,65504);c(2,0x2e5260)
  def setup_head(k,dag):
   edge=f'edge{dag}';done=f'head{dag}';ready=f'ready{dag}'
   i(6,10,'-',k);bit(6,65535)
   e(f'COMP(R11,R{k});');g.jump('LT',edge)
   c(12,65504);e('COMP(R6,R12);');g.jump('GT',edge)
   g.lsh(0,6,2);i(0,9,'+',0);g.seti(dag,0);g.jump('',done)
   g.place(edge)
   # R6 = read offset, R1 = valid distance. Never read unwritten DDR.
   g.seti(dag,2);i(1,11,'-',k)
   c(12,-31)
   def silence():
    c(5,0)
    for j in range(32):g.stpost(dag,5)
   def partial():
    e(f'LCNTR = 32, DO stage{dag} UNTIL LCE;')
    c(5,0);e('R1 = PASS R1;');g.jump('LT',ready)
    c(12,65535);i(0,6,'AND',12);g.lsh(0,0,2);i(0,9,'+',0)
    g.seti(3,0);g.ldi(5,0,3)
    g.place(ready);g.inc(6);g.inc(1);g.raw(f'stage{dag}:');g.stpost(dag,5)
   g.if_(1,'LT',12,silence,partial,kind='i')
   g.seti(dag,2)
   if dag==1:c(2,DUB+0xc00)
   g.place(done)
  setup_head(4,1);r(3,24);e('COMP(R3,R4);');g.jump('EQ','single')
  setup_head(3,0)
  g.place('single')
  g.lsh(0,10,2);i(0,9,'+',0);g.seti(3,0)
  c(12,32);i(10,10,'+',12);i(11,11,'+',12);bit(10,65535)
  c(12,65536);i(11,11,'MIN',12);w(22,10);w(23,11)
  r(10,33);r(11,34);r(9,35)
  e('COMP(R3,R4);');g.jump('EQ','stream')
  def delaysample(change):
   r(4,32)
   if change:fc(6,0)
   else:r(6,36)
   endlabel='dubfade' if change else 'dubsteady'
   e(f'LCNTR = 32, DO {endlabel} UNTIL LCE;')
   begin();g.ldpost(1,1)
   if change:
    g.ldpost(2,0)
    f(1,1,'-',2);f(1,1,'*',6);f(1,1,'+',2);cn(6,'+',1/32)
   # Feedback HP -> LP -> rational soft saturation.
   f(1,1,'-',13)
   f(2,1,'*',10);f(13,13,'+',2)
   f(1,1,'-',14)
   f(1,1,'*',11);f(14,14,'+',1)
   magnitude(2,14)
   f(2,2,'*',9);cn(2,'+',1);e('F3 = RECIPS F2;')
   f(2,2,'*',3);fc(12,2);f(2,12,'-',2);f(3,3,'*',2);f(1,14,'*',3)
   f(3,1,'*',4);f(3,3,'+',5);limit(3,3)
   g.stpost(3,3)
   # Duck only the wet return. The feedback line continues through the duck.
   magnitude(2,5);cn(15,'*',.99973);f(15,15,'MAX',2)
   if change:r(3,36)
   f(3,3 if change else 6,'*',15);cn(3,'+',1);e('F2 = RECIPS F3;');f(1,1,'*',2)
   mix(1,endlabel)
  delaysample(True);g.jump('','states')
  g.place('stream');delaysample(False);g.jump('','states')
  g.place('states')
  for n,k in [(13,25),(14,26),(15,27)]:w(k,n)
  r(0,31);w(24,0)
 g.jump_abs('',end,'fxreturn')
 code=loc115.asm(g,name,DUB if dub else FOLD)
 if not dub:return code
 # Separate staging pad in the same L2 allocation, only if BOTH heads
 # hit an edge at once. All words are overwritten before reading them.
 assert len(code)<=0xc00
 return code.ljust(0xc00+128,b'\0')
def dispatcher(base):
 # Recreate the existing HW122 dispatcher first, then change the 0x6 branch only.
 src=inspect.getsource(fx.extra)
 src=src.replace("c(12,0x1000);cmp(0,'EQ',12,'badfx');","").replace("g.jump('','capture')",f"""c(12,5);e('COMP(R7,R12);');g.jump_abs('EQ',{sw(dp.FX)},'Disperser')
 g.jump('','capture')""")
 old=fx.extra
 try:
  exec(src,fx.__dict__);orig=df.kernel()
  assert bs.read_span(base,fx.BASE,len(orig))==orig
  src=src.replace("c(12,0x2000);cmp(0,'EQ',12,'badfx')","c(12,0x2000);g.if_(0,'EQ',12,lambda:mask(3,1,0xf180),kind='i')")
  # Only Reverse carries eight payload bits in TIME and SYNC.
  src=src.replace("mask(7,3,0x2000)\n   g.ifz(7,'EQ',lambda:mask(0,0,127))","g.lsh(7,3,-12);c(12,7);g.if_(7,'NE',12,lambda:mask(0,0,127),kind='i')")
  src=src.replace("g.jump('','capture')",f"""c(12,6);e('COMP(R7,R12);');g.jump('NE','capture')
 L(0,0);mask(0,0,128);g.jump_abs('EQ',{sw(FOLD)},'Wavefold');g.jump_abs('',{sw(DUB)},'Dub')""")
  exec(src,fx.__dict__);updated=df.kernel()
 finally:fx.extra=old
 sig=inst(0x1009,df.SAVE+52);assert orig.count(sig)==updated.count(sig)==1
 end=sw(fx.BASE+updated.index(sig))
 print('FX dispatcher',len(orig),len(updated),'exit',hex(end))
 assert sw(fx.BASE+orig.index(sig))==0xbed4be
 disp=dp.pad(dp.disp(0xbed4be))
 assert bs.read_span(base,dp.FX,len(disp))==disp
 changed=dp.pad(dp.disp(end))
 assert sum(x!=y for x,y in zip(disp,changed))<=4 and len(disp)==len(changed)
 newer=dp.pad(updated);boundary=0x200db700
 assert fx.BASE+len(newer)<boundary
 out=bytearray()
 for h in bs.walk(base).blocks:
  if h.target==fx.BASE:out+=bs.block(fx.BASE,newer)
  elif h.target==0x200da9a0:
   assert h.flags==bs.FLAG_FILL and h.argument==0
   stop=h.target+h.count;pos=fx.BASE+len(newer)
   out+=bs.block(pos,flags=bs.FLAG_FILL,count=stop-pos)
  elif h.target==dp.FX:out+=bs.block(dp.FX,changed)
  else:out+=base[h.offset:h.end]
 return bytes(out),{FOLD:effect(False,end),DUB:effect(True,end),TABLE:table()}
if __name__=='__main__':
 modified,chunks=dispatcher(img)
 for a,b in chunks.items():print(hex(a),len(b))
