"""CYCLE. HW126 plus one voice and a packet type in the existing TDM stream."""
from loc115 import *
import engine as e,inspect,frame48,drum_layout as dr
from dnfw.perc import machines as M,program as P,live,costs
from dnfw.firmware.load import load
import loc115 as loc
p=Path(__file__).resolve().parent
loc.p=p
img=load((p.parents[2]/'builds/HW126/DN2-HW126-OS1.11.syx').read_bytes()).container.find(7).unpack()
assert img==(p.parent/'diagnostic126/final7.bin').read_bytes()
WT=0x8a000000
CODE=0x200e7c00
DIRWT=0x200e8c00
SCR=0x200bf000
assert WT+128*262144==0x8c000000
def receiver():
 # Rebuild and check original HW109 receiver in isolation.
 d=dict(vars(e),W=p);exec(inspect.getsource(e.compiled),d)
 changes=(p.parent/'twin109/dsp109.py').read_text()
 ctx=dict(e=type('Obj',(),{})(),inspect=inspect,s=inspect.getsource(e.rx))
 exec(changes[changes.index('def sub('):changes.index('exec(s,e.__dict__)')],ctx)
 s=ctx['s'];exec(s,d)
 old=d['rx']()
 assert old==bs.read_span(img,e.BASE+8192,len(old))
 at=s.index(" p.iconst(12,64);bail(9,'GE',12)")
 s=s[:at]+s[s.index(' def word(',at):]
 s=s.replace(' p.iconst(12,240000);',""" wtack=p.label('wtack')
 p.iconst(12,192);bail(9,'GE',12);p.iconst(12,64)
 p.if_(9,'GE',12,lambda:wtcopy(p,bail,wtack),kind='i')
 p.iconst(12,240000);""").replace('p.place(ack);','p.place(ack);p.place(wtack);')
 d.update(wtcopy=wtcopy)
 exec(s,d);return d['rx']()
def wtcopy(g,bail,ack):
 # 64..191. Word 3/4 = frames | gain * 256. Word 5/6 = PCM offset.
 c=g.iconst;i=g.iop
 c(12,64);i(9,9,'-',12)
 c(12,255);i(4,10,'AND',12);c(12,1);bail(4,'LT',12);c(12,64);bail(4,'GT',12)
 g.lsh(5,10,-8);c(12,10000);bail(5,'LT',12);c(12,99999);bail(5,'GT',12)
 g.lsh(6,4,11);c(12,0);bail(11,'LT',12);bail(11,'GE',6)
 c(12,1);i(0,11,'AND',12);c(12,0);bail(0,'NE',12)
 g.lsh(8,9,3);c(12,DIRWT);i(8,8,'+',12);g.seti(3,8)
 def begin():
  g.sti(0,3,11);g.st(SCR+64,9);g.st(SCR+68,10)
 def more():
  for k,r in [(64,9),(68,10),(72,11)]:g.ld(8,SCR+k);bail(r,'NE',8)
 g.ifz(11,'EQ',begin,more)
 g.lsh(8,9,18);c(12,WT);i(8,8,'+',12);g.lsh(0,11,1);i(8,8,'+',0);g.seti(1,8)
 c(8,e.RX+28);g.seti(2,8)
 i(7,6,'-',11);c(12,248);i(7,7,'MIN',12);i(11,11,'+',7);g.lsh(7,7,-1)
 def copy():
  g.ldpost(0,2);g.ldpost(1,2);g.lsh(1,1,16);i(0,0,'OR',1);g.stpost(1,0)
 g.loop_r(7,None,copy)
 def publish():
  c(12,0);g.float_(5,5,12);g.fconst(12,32768/(32767*10000));g.fop(5,5,'*',12)
  g.sti(1,3,5);g.sti(0,3,4);c(11,0)
 g.if_(11,'EQ',6,publish,kind='i')
 g.st(SCR+72,11);g.jump('',ack)
def voice():
 g=z.start('cycle')
 L=live.layout(sin=ft.SINE);C=L.C;L.T['exp2']=ft.EXP
 c=g.iconst;f=g.fop;i=g.iop;fc=g.fconst
 def k(r,op,x):
  fc(12,x);f(r,r,op,12)
 def get(r,j):g.ld(r,SCR+4*j)
 def put(j,r):g.st(SCR+4*j,r)
 c(12,14);g.e('COMP(R0,R12);');g.jump_abs('NE',sw(0x200e4000),'VECTOR/SPECTRAL/TWIN')
 g.ld(9,C['t']);P.t146(g,10,9);frame48.prepare(g)
 for j,slot in enumerate(dr.slots[:8]):
  frame48.fetch(g,slot);c(12,32512);i(4,4,'MIN',12);c(12,0);i(4,4,'MAX',12)
  if j in (1,5):g.lsh(4,4,-8)
  else:
   c(12,-8);g.float_(4,4,12)
   if j in (0,3):k(4,'-',64)
   if j==3:k(4,'*',.96/64)
   if j in (2,4,6,7):k(4,'*',1/127)
  put(j,4)
 get(9,1);g.lsh(8,9,3);c(12,DIRWT);i(8,8,'+',12);g.seti(1,8)
 g.ldi(10,0,1);g.ldi(11,1,1)
 g.ld(0,C['buf']);g.seti(3,0)
 g.ld(0,C['sbase']);g.seti(2,0)
 done=g.label('done')
 def silent():
  c(0,0);M.vs(g,'on',0)
  c(5,32);g.loop_r(5,None,lambda:g.stpost(3,0))
  g.jump('',done)
 g.ifz(10,'EQ',silent)
 put(8,11);c(12,1);i(10,10,'-',12);put(9,10)
 # Per-slot state, free-running on re-trig, initialise position without sliding from 0.
 get(4,2);get(5,7)
 M.v(g,0,'on');c(12,1270)
 def reset():
  M.vs(g,'on',12);c(0,0);g.sti(14,2,0);g.sti(15,2,4);g.sti(16,2,0)
 g.if_(0,'NE',12,reset,kind='i')
 g.ldi(6,15,2);get(7,6);k(7,'*',-.992);k(7,'+',1);f(7,7,'*',7);k(7,'MAX',.003)
 f(4,4,'-',6);f(4,4,'*',7);f(4,4,'+',6);k(4,'MAX',0);k(4,'MIN',1);g.sti(15,2,4)
 get(10,9);c(12,0);g.float_(6,10,12);f(4,4,'*',6);g.trunc(0,4);g.float_(6,0,12);f(13,4,'-',6)
 c(12,1);i(1,12,'+',0);i(1,1,'MIN',10)
 get(9,1);g.lsh(9,9,18);c(12,WT);i(9,9,'+',12)
 for r in (0,1):
  g.lsh(2,r,12);i(2,9,'+',2);put(10+r,2)
 g.ld(4,C['lev']);get(5,0);f(4,4,'+',5);k(4,'-',69);k(4,'*',1/12);M.exp2(g,L,4,4)
 k(4,'*',440/48000);k(4,'MIN',.46);k(4,'*',2**30);g.trunc(9,4)
 get(10,10);get(11,11)
 get(4,7);k(4,'*',.63);g.ldi(14,16,2);g.sti(16,2,4)
 f(15,4,'-',14);k(15,'*',1/32)
 get(7,3);get(6,8);g.ldi(8,14,2)
 # Sub uses the same 32-bit fixed point clock at /2 or /4.
 get(0,5);c(12,64);c(4,1);g.if_(0,'GE',12,lambda:c(4,0),kind='i');put(12,4)
 g.e('LCNTR = 32, DO wtend UNTIL LCE;')
 g.lsh(0,8,2);g.lsh(0,0,-1);c(12,-31);g.float_(0,0,12)
 fc(12,1);f(1,12,'-',0);f(1,1,'*',0);f(1,1,'*',7);f(0,0,'+',1)
 k(0,'*',2048);k(0,'MIN',2047.9998779296875)
 g.trunc(1,0);c(12,0);g.float_(2,1,12);f(0,0,'-',2)
 def lookup(dst):
  # Two adjacent packed signed 16-bit samples per external 32-bit word.
  g.lsh(2,1,-1);g.lsh(2,2,2)
  g.lsh(3,1,4);c(12,16);i(3,3,'AND',12);i(3,12,'-',3)
  c(12,0xffff0000)
  for reg,r in [(10,dst),(11,5)]:
   i(5,reg,'+',2);g.seti(1,5);g.ldi(r,0,1);g.e(f'R{r} = LSHIFT R{r} BY R3;');i(r,r,'AND',12)
  c(12,-31);g.float_(dst,dst,12);g.float_(5,5,12)
  f(5,5,'-',dst);f(5,5,'*',13);f(dst,dst,'+',5)
 lookup(4);g.inc(1);c(12,2047);i(1,1,'AND',12)
 # Save first value while computing the second.
 put(13,4);lookup(4);get(2,13)
 f(4,4,'-',2);f(4,4,'*',0);f(4,4,'+',2);f(4,4,'*',6)
 get(1,12);g.e('R1 = LSHIFT R8 BY R1;');c(12,-30);g.float_(1,1,12)
 g.e('F1 = ABS F1;');k(1,'-',1);get(0,4);f(1,1,'*',0);f(4,4,'+',1)
 i(8,8,'+',9);f(14,14,'+',15);f(4,4,'*',14)
 g.raw('wtend:');g.stpost(3,4);g.sti(14,2,8)
 g.place(done);g.jump_abs('',0xbe12bf,'normal output')
 return loc.asm(g,'cycle',CODE)
def pad(v):return v+bytes(-len(v)%32)
def build():
 v=pad(voice());rx=pad(receiver())
 print('kernel',len(v),'rx',len(rx));assert len(v)<=DIRWT-CODE and len(rx)<=4096
 out=bytearray()
 for b in bs.walk(img).blocks:
  if b.target==e.BASE+8192:
   out+=bs.block(b.target,rx)+bs.block(b.target+len(rx),flags=bs.FLAG_FILL,count=4096-len(rx))
  elif e.BASE+8192<b.target<e.BASE+12288:assert b.flags==bs.FLAG_FILL
  else:out+=img[b.offset:b.end]
 assert not any(b.target<DIRWT+1024 and b.target+b.count>CODE for b in bs.walk(img).blocks)
 out=bytearray(bs.insert_before_final(out,bs.block(CODE,v)+bs.block(DIRWT,flags=bs.FLAG_FILL,count=1024)))
 def change(a,b,c):
  assert bs.read_span(out,a,len(b))==b and len(b)==len(c),hex(a)
  bs.write_span(out,a,c)
 a=bytes.fromhex('8c0f11002cc3')
 orig=bs.read_span(img,lo,0x11220);assert orig.count(a)==17
 for j in range(len(orig)-5):
  if orig[j:j+6]==a:change(lo+j,a,bytes.fromhex('8c0f12002cc3'))
 change(D.l2_sw_to_load(0xbe12b6),jump(sw(0x200e4000)),jump(sw(CODE)))
 for a,old,val in [(D.dm_to_load(D.LOOKUP16_DM),0,5),(D.dm_to_load(ft.COST),0,12500),(D.WORST_DDR+costs.MNM_BASE*4,16837216,10000)]:
  change(a+72,struct.pack('<I',old),struct.pack('<I',val))
 data=D._finish(out);assert len(data)<1048576
 (p/'final7.bin').write_bytes(data)
 print('DSP',len(data),'room',1048575-len(data))
if __name__=='__main__':build()
