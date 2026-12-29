from loc115 import *
import drum_layout as dr,frame48,west_layout as wv
from dnfw.perc import machines as M,program as P,live
VEC=0x200e4000
SPEC=0x200e6000
SCR=0x200e9000
FX=0x200a8000
assert bs.read_span(data,wv.BANK,len(wv.bank))==wv.bank
def engine(vector):
 name='vect' if vector else 'spect'
 g=z.start(name)
 C=(L:=live.layout(sin=ft.SINE)).C;L.T['exp2']=ft.EXP
 f=g.fop;i=g.iop;c=g.iconst;fc=g.fconst
 def cn(r,op,v):
  fc(12,v);f(r,r,op,12)
 def mem(r,op,k):
  g.ld(12,SCR+4*k);f(r,r,op,12)
 def get(r,k):g.ld(r,SCR+4*k)
 def put(k,r):g.st(SCR+4*k,r)
 if vector:
  # Entry replaces the comparison against TWIN. Old IDs follow unchanged branches.
  c(12,11);g.e('COMP(R0,R12);');g.jump_abs('LT',0xbe12c2,'legacy');g.jump_abs('EQ',0xbdc000,'twin')
  c(12,13);g.e('COMP(R0,R12);');g.jump_abs('EQ',sw(SPEC),'spectral')
 g.ld(9,C['t']);P.t146(g,10,9);frame48.prepare(g)
 for k,s in enumerate(dr.slots[:16]):
  frame48.fetch(g,s);c(12,32512);i(4,4,'MIN',12)
  if k:g.lsh(4,4,-8)
  c(12,0 if k else -8);g.float_(4,4,12)
  if k==0:cn(4,'-',64)
  elif vector and 8<=k<=11:
   cn(4,'*',48/127);cn(4,'+',.5);g.trunc(4,4);c(12,0);g.float_(4,4,12);cn(4,'-',24)
  elif vector and 4<=k<=7:pass
  elif not vector and k in (4,5):
   cn(4,'-',64);cn(4,'*',1/64)
  else:cn(4,'*',1/127)
  put(k,4)
 g.ld(0,C['sbase']);g.seti(2,0)
 M.v(g,0,'on');c(12,1151 if vector else 1152)
 def reset():
  M.vs(g,'on',12);c(4,0)
  for j in range(14,30):g.sti(j,2,4)
 g.if_(0,'NE',12,reset,kind='i')
 # Free-running phases on retriggers, weighted gains interpolated across 32 samples.
 g.ld(4,C['lev']);mem(4,'+',0);cn(4,'-',69);cn(4,'*',1/12);put(16,4)
 if not vector:
  M.exp2(g,L,4,4);cn(4,'*',440/48000);put(16,4)
  # Center spans partials 1..8. Width is the inverse bandwidth of the triangular window.
  get(4,1);cn(4,'*',7);put(1,4)
  get(4,2);fc(12,1);f(4,12,'-',4);f(4,4,'*',4);cn(4,'*',1.4);cn(4,'+',.12);put(2,4)
 for k in range(4 if vector else 8):
  if vector:
   get(4,3);cn(4,'*',[-.17,.08,-.08,.17][k]);mem(4,'+',8+k);cn(4,'*',1/12);mem(4,'+',16);M.exp2(g,L,4,4);cn(4,'*',440/48000)
   get(5,1);get(6,2);fc(12,1.)
   if not k&1:f(5,12,'-',5)
   if not k&2:f(6,12,'-',6)
   f(5,5,'*',6);mem(5,'*',12+k);cn(5,'*',.52)
   # Morph at exact 0,42,84,127. 5 band-limited banks shared with WEST.
   get(13,4+k);c(10,wv.BANK)
   for h in (16,8,4,2):
    fc(12,.39/h);g.if_(4,'GT',12,lambda:(c(12,2064),i(10,10,'+',12)))
   def shift():
    cn(13,'-',42);c(12,516);i(10,10,'+',12)
   fc(12,42);g.if_(13,'GE',12,shift)
   fc(12,42);g.if_(13,'GE',12,lambda:(shift(),cn(13,'*',42/43)))
   cn(13,'*',1/42);c(12,516);i(11,10,'+',12)
  else:
   get(4,6);cn(4,'*',.008*k*k);cn(4,'+',1);cn(4,'*',k+1);mem(4,'*',16)
   get(5,1);cn(5,'-',k);g.e('F5 = ABS F5;');mem(5,'*',2);cn(5,'MIN',1);mem(5,'*',3)
   fc(12,1);f(5,12,'-',5);mem(5,'*',8+k);mem(5,'*',7)
   # Negative balance isolates even partials. Positive isolates odd.
   get(6,4);cn(6,'*',1 if not k&1 else -1);cn(6,'MIN',0);cn(6,'+',1);f(5,5,'*',6)
   get(6,5);cn(6,'*',(k-3.5)/4);cn(6,'+',1);f(5,5,'*',6);cn(5,'*',.36)
   c(10,ft.SINE)
  # Smoothly remove components in the final 3.4 kHz instead of folding above Nyquist.
  fc(12,.48);f(6,12,'-',4);cn(6,'*',1/.07);cn(6,'MAX',0);cn(6,'MIN',1);f(5,5,'*',6)
  cn(4,'MIN',.48);cn(4,'*',2**32);g.trunc(9,4)
  g.ldi(8,14+k,2);g.ldi(14,22+k,2);g.sti(22+k,2,5)
  f(15,5,'-',14);cn(15,'*',1/32)
  # One voice at a time. Keep sums in 32 private unused words of L1.
  last=k==(3 if vector else 7)
  c(0,0x2e5300);g.seti(4,0)
  if last:g.ld(0,C['buf']);g.seti(3,0)
  bits=25 if vector else 24
  c(12,-bits)
  g.e(f'LCNTR = 32, DO {name}end{k} UNTIL LCE;')
  g.lsh(0,8,-bits);g.lsh(0,0,2)
  g.lsh(1,8,32-bits);g.lsh(1,1,bits-32);g.float_(1,1,12)
  def lookup(base,d):
   i(3,base,'+',0);g.seti(1,3);g.ldi(d,0,1);g.ldi(3,1,1)
   f(3,3,'-',d);f(3,3,'*',1);f(d,d,'+',3)
  lookup(10,2)
  if vector:
   lookup(11,5);f(5,5,'-',2);f(5,5,'*',13);f(2,2,'+',5)
  i(8,8,'+',9);f(14,14,'+',15);f(2,2,'*',14)
  if last:g.ldpost(6,4);f(2,2,'+',6)
  elif k:g.ldi(6,0,4);f(2,2,'+',6)
  g.raw(f'{name}end{k}:');g.stpost(3 if last else 4,2)
  g.sti(14+k,2,8)
 g.jump_abs('',0xbe12bf,'normal output')
 return asm(g,name,VEC if vector else SPEC)
def pad(blob):return blob+bytes(-len(blob)%32)
def synth(base):
 from dnfw.perc import costs as C
 img=bytearray()
 for h in bs.walk(base).blocks:
  if h.target in (0x282dee44,0x282e5240):
   assert h.flags==bs.FLAG_FILL and h.argument==0 and h.count>=64
   img+=bs.block(h.target,bytes(32))+bs.block(h.target+32,flags=bs.FLAG_FILL,count=h.count-32)
  else:img+=base[h.offset:h.end]
 def modify(adr,old,new):
  assert len(old)==len(new) and bs.read_span(img,adr,len(old))==old,hex(adr)
  bs.write_span(img,adr,new)
 a=bytes.fromhex('8c0f0f002cc3')
 assert blob.count(a)==17
 for pc in find(a):
  modify(D.l2_sw_to_load(int(pc,16)),a,bytes.fromhex('8c0f11002cc3'))
 modify(D.l2_sw_to_load(0xbe12b6),bytes.fromhex('8c0f0b000cc3'),jump(sw(VEC)))
 def pair(base,old,x,y):
  modify(base+16*4,struct.pack('<2I',old,old),struct.pack('<2I',x,y))
 pair(D.dm_to_load(D.LOOKUP16_DM),0,5,5)
 pair(D.dm_to_load(ft.COST),0,15000,17500)
 pair(D.WORST_DDR+C.MNM_BASE*4,16837216,12000,14000)
 a,b=pad(engine(True)),pad(engine(False))
 print('Synth sizes',len(a),len(b))
 assert VEC+len(a)<=SPEC and SPEC+len(b)<=SCR
 assert not any(lo<SCR+128 and lo+len(raw)>VEC for lo,raw in bs.load_regions(img))
 return D._finish(bytearray(bs.insert_before_final(img,bs.block(VEC,a)+bs.block(SPEC,b)+bs.block(SCR,flags=bs.FLAG_FILL,count=128))))
if __name__=='__main__':
 (p/'syn7.bin').write_bytes(synth(data))
