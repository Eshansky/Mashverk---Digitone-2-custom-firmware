"""Shared voice dispatcher for Tape and Reverse. All RAM indices are local to one voice."""
import opt101
from dnfw.image import bootstream as bs
BASE=0x200d9200
STATE=0x200de000
RAM=0x84800000
HISTORY_END=0x200dd800
def install(data,code):
 assert len(code)<=opt101.HISTORY-BASE and opt101.HISTORY+16*opt101.STRIDE<=HISTORY_END
 tbl=code+bytes((-len(code))%32)
 print('Insert code',len(code),'end',hex(BASE+len(code)),'state end',hex(STATE+16*256))
 assert BASE+len(tbl)<STATE and STATE+16*256<=0x200e0200
 out=bytearray();hits=0
 end=BASE+len(tbl)
 for h in bs.walk(data).blocks:
  if h.target==0x200d9104:
   assert h.count==0x716c and h.flags==bs.FLAG_FILL and not h.argument
   out+=bs.block(h.target,flags=bs.FLAG_FILL,count=BASE-h.target)
   out+=bs.block(BASE,tbl)
   out+=bs.block(end,flags=bs.FLAG_FILL,count=h.target+h.count-end)
   hits+=1
  else:out+=data[h.offset:h.end]
 assert hits==1
 return bytes(out)
def extra(g,S):
 e=g.e;f=g.fop;L=lambda d,k:g.ldi(d,k,2);T=lambda k,s:g.sti(k,2,s)
 c=g.iconst;fc=g.fconst
 def i(d,a,op,b):
  if op=='+' and a<8:
   if b>=8:a,b=b,a
   else:g.ipass(12,a);a=12
  g.iop(d,a,op,b)
 def mask(d,a,v):c(12,v);i(d,a,'AND',12)
 def eq(a,k,then):c(12,k);g.if_(a,'EQ',12,then,kind='i')
 def cmp(a,cond,b,lab):e(f'COMP(R{a},R{b});');g.jump(cond,lab)
 def scale(d,j,amt=1,bias=0):
  L(d,11+j);c(12,0);g.float_(d,d,12);fc(12,amt/127);f(d,d,'*',12)
  if bias:fc(12,bias);f(d,d,'+',12)
 def clamp(d,lim=1):
  fc(12,-lim);f(d,d,'MAX',12);fc(12,lim);f(d,d,'MIN',12)
 def sample():
  e('R5 = DM(I4,M6);')
  g.lsh(0,5,-23);mask(0,0,255);g.if_(0,'EQ',12,lambda:c(5,0),kind='i')
 def rng():
  L(0,29);c(12,1664525);e('R0 = R0 * R12 (SSI);');c(12,1013904223);i(0,0,'+',12);T(29,0)
  c(12,-31);g.float_(0,0,12)
 # Entry I2 = private lane, R1 = command, R9 = physical voice.
 g.place('newfx')
 mask(3,1,0xf100);mask(4,1,0xff00);g.lsh(6,1,-9);mask(6,6,7)
 # Reject the two retired packet IDs, including stale packets during a switch.
 mask(0,3,0x3000);c(12,0x1000);cmp(0,'EQ',12,'badfx');c(12,0x2000);cmp(0,'EQ',12,'badfx')
 L(0,0);cmp(0,'EQ',3,'samefx')
 c(0,0)
 for k in [1,2,*range(19,52)]:T(k,0)
 T(0,3);c(0,0x1dc25101);i(0,0,'+',9);T(29,0)
 g.place('samefx')
 g.ifz(6,'EQ',lambda:g.jump('','storefx'))
 L(0,1);cmp(4,'NE',0,'badfx')
 g.place('storefx')
 c(12,512);i(0,4,'+',12);T(1,0)
 e('R0 = I2;');g.lsh(4,6,2);i(0,0,'+',4);g.seti(3,0);mask(0,1,255);g.sti(3,3,0)
 # While a fresh loop waits for its first complete packet, prime bank zero.
 c(12,7);cmp(6,'NE',12,'nofxcommit')
 for j in range(8):
  L(0,3+(j+1)%8)
  if j not in (0,4):mask(0,0,127)
  else:
   mask(7,3,0x2000)
   g.ifz(7,'EQ',lambda:mask(0,0,127))
  T(11+j,0)
 c(0,1);T(2,0);c(0,0);T(1,0)
 g.place('nofxcommit')
 g.lsh(7,3,-12)
 g.lsh(0,9,18);c(12,RAM);i(0,0,'+',12);T(30,0)
 g.lsh(0,9,2)
 import live77_dsp as z
 c(12,z.P.BUFFERS);i(0,0,'+',12);g.seti(1,0);g.ldi(0,0,1)
 g.ifz(0,'EQ',lambda:g.jump('','badfx'))
 g.seti(4,0);g.seti(5,0)
 L(0,2);g.ifz(0,'EQ',lambda:g.jump('','primefx'))
 g.st(S+52,9)
 scale(4,7);T(20,4);L(8,19);f(14,4,'-',8);fc(12,1/32);f(14,14,'*',12);T(21,14)
 # MIX=0: bit-exact dry; clear old loop and magnetic history.
 g.ifz(4,'EQ',lambda:g.jump('','offfx'))
 c(12,4);cmp(7,'EQ',12,'tape')
 g.jump('','capture')
 g.place('badfx');c(0,0);T(0,0);T(1,0);T(2,0);g.jump('','next')
 g.place('primefx')
 c(12,7);cmp(7,'LT',12,'dry100')
 L(1,22);c(12,224);cmp(1,'GE',12,'dry100')
 L(0,30);g.lsh(3,1,2);i(0,0,'+',3);g.seti(3,0)
 e('LCNTR = 32, DO primeend UNTIL LCE;');sample();g.stpost(5,5);g.raw('primeend:');g.stpost(3,5)
 c(12,32);i(1,1,'+',12);T(22,1);g.jump('','next')
 g.place('dry100')
 e('LCNTR = 32, DO dryend UNTIL LCE;');sample();g.raw('dryend:');g.stpost(5,5);g.jump('','next')
 g.place('offfx')
 c(0,0)
 for k in [19,22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,*range(39,52)]:T(k,0)
 g.jump('','endfx')
 g.place('tape')
 import tape104
 tape104.emit(g,scale,rng)
 # Reverse. Ping-pong buffers 32768 floats each per voice.
 # 22 write offset, 23 read phase Q14, 24 read bank ready, 25 write bank,
 # 26 current length, 27 filtered feedback, 31 last sample.
 g.place('capture')
 L(4,15);mask(4,4,3);g.lsh(4,4,8);L(0,11);i(4,4,'+',0)
 c(12,8);g.if_(4,'LT',12,lambda:c(4,8),kind='i');g.lsh(4,4,5)
 L(1,26);cmp(4,'EQ',1,'samesize')
 def resetbank():
  c(0,0)
  for k in [22,23,24,25,27,28,31,32,33,36]:T(k,0)
 g.ifz(1,'NE',resetbank);T(26,4)
 g.place('samesize')
 L(0,30);L(3,25);i(1,0,'+',3);L(2,22);g.lsh(6,2,2)
 i(1,1,'+',6);g.seti(3,1)
 # A bank is private until all its samples have been written.
 L(0,24);g.ifz(0,'NE',lambda:g.jump('','reading'))
 e('LCNTR = 32, DO capend UNTIL LCE;');sample();g.stpost(5,5);g.raw('capend:');g.stpost(3,5)
 g.jump('','advance')
 g.place('reading')
 L(0,36)
 def startup():
  c(1,1);T(36,1);c(0,0);T(19,0);L(1,20);fc(12,1/32);f(1,1,'*',12);T(21,1)
 g.ifz(0,'EQ',startup)
 L(6,30);c(12,131072);i(0,12,'-',3);i(6,6,'+',0)
 L(3,23);L(8,13);g.lsh(10,4,14)
 c(9,0);c(11,0);c(15,0)
 def reverse():
  g.lsh(8,8,8);L(0,13);eq(0,127,lambda:c(8,32768))
  L(0,16)
  def backward():
   c(1,0);i(8,1,'-',8)
   # First reverse sample starts at the final valid position.
   L(1,33)
   def tail():
    c(12,16384);i(3,10,'-',12);c(0,1);T(33,0)
   g.ifz(1,'EQ',tail)
  g.ifz(0,'NE',backward)
  scale(9,1,.82);scale(11,6,.95,.035)
  L(15,27)
 reverse()
 # Boundary smoothing is a short crossfade from the previous endpoint.
 # Store per-sample slope based on the selected width (1..128 samples).
 L(0,14);g.inc(0);c(12,0);g.float_(0,0,12);e('F7 = RECIPS F0;')
 fc(12,2);f(1,7,'*',0);f(1,12,'-',1);f(7,7,'*',1)
 L(14,34);L(13,31)
 import loop101
 loop101.emit(g)
 g.place('advance')
 c(12,32);i(2,2,'+',12)
 cmp(2,'LT',4,'offset')
 c(2,0)
 L(3,25);c(12,131072);i(3,12,'-',3);T(25,3);c(0,1);T(24,0)
 c(0,0);T(34,0)
 g.place('offset');T(22,2)
 g.place('endfx');g.ld(9,S+52);L(0,20);T(19,0);g.jump('','next')
