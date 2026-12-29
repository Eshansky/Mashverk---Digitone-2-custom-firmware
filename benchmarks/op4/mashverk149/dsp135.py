"""BUS uses the last completed pre-level mono track tap. No dependencies on voice order."""
from kernel import *
from settings135 import *
from dnfw.perc import costs
def bus():
 g=z.start('bus');c=g.iconst;f=g.fop;i=g.iop;fc=g.fconst
 C=live.layout(sin=ft.SINE).C
 g.ld(9,C['t']);P.t146(g,10,9);frame48.prepare(g)
 frame48.fetch(g,32);g.lsh(6,4,-11);c(12,15);i(6,6,'AND',12)
 frame48.fetch(g,43);c(12,32512);i(4,4,'MIN',12)
 c(12,-15);g.float_(4,4,12)
 g.lsh(8,9,2);c(12,MAP+16);i(8,8,'+',12);g.seti(1,8);g.sti(0,1,4)
 # A rest between hits must not put a held input to sleep. Only an admitted
 # BUS can touch *its own* quiet count. Leave the guard's strike flags intact.
 # AMP stage at 0x2547a0+44*v+28 (SHARC 0xb80345), 4 release, 5 idle.
 # Read the envelope only once the slot is approaching the 64-quiet-block cut.
 g.lsh(8,9,2);c(12,P.MNM_SCRATCH+P.RESTS_OFF);i(0,8,'+',12);g.seti(1,0)
 g.ldi(4,0,1);c(12,56);g.e('COMP(R4, R12);');g.jump('LT','routed')
 g.lsh(0,8,3);i(0,8,'+',0);g.lsh(8,8,1);i(0,8,'+',0)
 c(12,0x2547a0+28);i(0,12,'+',0);g.seti(3,0);g.ldi(2,0,3)
 c(12,4);g.e('COMP(R2, R12);');g.jump('LT','listening')
 g.jump('GT','routed')
 # During release continue only while the ramp still passes signal.
 g.ldi(2,3,3);c(12,0x7fffffff);i(2,2,'AND',12);c(12,0x37800000)
 g.e('COMP(R2, R12);');g.jump('LT','routed')
 g.place('listening');c(0,0);g.sti(0,1,0)
 g.place('routed')
 g.lsh(8,9,1);P.half(g,5,2650,8);c(12,15);i(5,5,'AND',12)
 # Current destinations become the exclusion mask for the next block.
 c(2,1);g.e('R3 = LSHIFT R2 BY R5;');g.ld(4,MAP);i(4,4,'OR',3);g.st(MAP,4)
 g.e('R3 = LSHIFT R2 BY R6;');g.ld(4,MAP+4);i(4,4,'AND',3)
 g.ld(0,C['buf']);g.seti(3,0)
 g.ifz(4,'NE',lambda:g.jump('','blocked'))
 g.e('COMP(R5,R6);');g.jump('EQ','blocked')
 g.e('R3 = LSHIFT R2 BY R9;');g.ld(4,MAP+8);i(4,4,'OR',3);g.st(MAP+8,4)
 g.lsh(6,6,8);c(12,0x259f68);i(6,12,'+',6);g.seti(1,6)
 # The original OSC bus uses +/- 1. The pre-level tap includes the stock gain.
 fc(5,3.2768)
 g.e('LCNTR = 32, DO copyend UNTIL LCE;')
 g.ldpost(0,1);f(0,0,'*',5);g.raw('copyend:');g.stpost(3,0)
 g.jump_abs('',0xbe12bf,'normal output')
 g.place('blocked');c(0,0);c(5,32);g.loop_r(5,None,lambda:g.stpost(3,0))
 g.jump_abs('',0xbe12bf,'silent')
 return loc.asm(g,'bus',BUS)
def side():
 # Just before stock voice summing. R15, I3, I13, M12 carry the caller's state.
 # Only volatile registers and the stock mixer's saved I0/1/2/4 are used.
 g=z.start('side');c=g.iconst;f=g.fop;i=g.iop;fc=g.fconst
 g.ld(0,MAP);g.st(MAP+4,0);c(0,0);g.st(MAP,0)
 g.ld(4,MAP+8);g.ifz(4,'NE',lambda:g.jump('','active'))
 g.st(MAP+12,0);g.jump('','returnmix')
 g.place('active')
 for r in (5,6,7,9,10):g.st(MAP+160+4*r,r)
 g.e('R9 = PASS R4;');g.st(MAP+8,0);g.ld(10,MAP+12);g.st(MAP+12,9)
 c(8,0)
 g.place('scan')
 c(12,1);i(0,9,'AND',12);g.jump('EQ','next')
 g.lsh(0,8,2);c(12,MAP+16);i(0,12,'+',0);g.seti(1,0);g.ldi(4,0,1);g.ldi(5,16,1);g.sti(16,1,4)
 g.lsh(1,8,8);g.lsh(2,8,9);c(12,DELAY);i(2,12,'+',2);g.seti(2,2)
 c(12,1);i(0,10,'AND',12);g.jump('NE','running')
 c(0,0);c(7,96);g.loop_r(7,None,lambda:g.stpost(2,0));g.seti(2,2);c(5,0)
 g.place('running')
 f(4,4,'-',5);fc(12,1/32);f(4,4,'*',12)
 c(12,0x257ee8);i(1,12,'+',1);g.seti(1,1);g.seti(4,1);g.seti(0,2)
 # Symmetric FIR. Keep the dry channels at centre tap, side in
 # quadrature. M/S folding now cancels exactly, with no left/right bias.
 fc(7,.1875)
 g.e('LCNTR = 32, DO spreadend UNTIL LCE;')
 g.ldpost(0,1);g.ldi(1,31,1);f(2,0,'+',1)
 g.ldpost(3,2);g.ldi(6,31,2);g.ldi(12,63,2)
 g.sti(32,0,1);g.stpost(0,0);f(0,3,'+',6);g.sti(63,2,0)
 f(2,2,'-',12);f(2,2,'*',7);f(5,5,'+',4);f(2,2,'*',5)
 f(0,3,'+',2);f(1,6,'-',2)
 g.sti(32,4,1);g.raw('spreadend:');g.stpost(4,0)
 g.place('next');g.inc(8);g.lsh(10,10,-1);g.lsh(9,9,-1);g.ifz(9,'NE',lambda:g.jump('','scan'))
 g.place('finished')
 for r in (5,6,7,9,10):g.ld(r,MAP+160+4*r)
 g.place('returnmix');g.e('I5 = 0x002578b8;');g.jump_abs('',0x1c1f9f,'resume')
 return loc.asm(g,'side',SIDE)
def pad(b):return b+bytes(-len(b)%32)
def build():
 loc.p=p
 base=(p.parent/'wt134out/final7.bin').read_bytes()
 v,b,s=map(pad,(voice(),bus(),side()))
 print('voice',len(v),'bus',len(b),'spread',len(s))
 assert len(v)<=DIRWT-CODE and BUS+len(b)<=SIDE and SIDE+len(s)<=MAP and DELAY+8192<D.L2_NOCACHE
 body=bytearray()
 for h in bs.walk(base).blocks:
  assert h.target>=DELAY+8192 or h.target+h.count<=BUS
  if h.target==CODE:
   assert h.count==3424
   body+=bs.block(CODE,v)
  else:body+=base[h.offset:h.end]
 dst=bytearray(bs.insert_before_final(body,bs.block(BUS,b)+bs.block(SIDE,s)+bs.block(MAP,flags=bs.FLAG_FILL,count=256+8192)))
 def change(a,b,c):
  assert bs.read_span(dst,a,len(b))==b and len(b)==len(c),(hex(a),bs.read_span(dst,a,len(b)),b)
  bs.write_span(dst,a,c)
 old=bytes.fromhex('8c0f12002cc3')
 orig=bs.read_span(base,lo,0x11220);assert orig.count(old)==17
 for j in range(len(orig)-5):
  if orig[j:j+6]==old:change(lo+j,old,bytes.fromhex('8c0f13002cc3'))
 change(D.sw_to_load(0x1c1f9c),bytes.fromhex('150f2500b878'),jump(sw(SIDE)))
 for t,peak in peak135.items():
  if t==12:
   change(D.dm_to_load(ft.COST)+48,struct.pack('<I',8950),struct.pack('<I',fixed135[t]))
   assert bs.read_span(dst,D.WORST_DDR+4*(costs.MNM_BASE+t),4)==struct.pack('<I',peak)
   continue
  for a,old,val in [(D.dm_to_load(D.LOOKUP16_DM),5 if t==18 else 0,5),(D.dm_to_load(ft.COST),12500 if t==18 else 0,fixed135[t]),(D.WORST_DDR+costs.MNM_BASE*4,10000 if t==18 else 16837216,peak)]:
   change(a+t*4,struct.pack('<I',old),struct.pack('<I',val))
 data=D._finish(dst);assert len(data)<1048576
 (p/'final7.bin').write_bytes(data)
 print('DSP',len(data),'room',1048575-len(data))
if __name__=='__main__':build()
