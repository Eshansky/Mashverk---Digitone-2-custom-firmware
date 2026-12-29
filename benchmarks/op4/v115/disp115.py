"""Dual cascades, four lossless lattice sections per band. 0x5000 is transport only."""
from synth115 import *
import inspect, math
TAB=FX+0x2000
def coeffs():
 result=[]
 for k in range(2):
  for n in range(128):
   if k==0:
    w=math.tau*round(45*(14000/45)**(n/127))/48000
    a=-math.cos(w)
   else:
    t=math.tan(math.pi*round(35*(6000/35)**(n/127))/48000)
    a=(1-t)/(1+t)
   result.extend([a,math.sqrt(1-a*a)])
 return struct.pack('<512f',*result)
def disp(end):
 g=z.start('disperse');c=g.iconst;fc=g.fconst;f=g.fop
 # This scratch is not persistent. Do not touch the old state at 29 and 30.
 used=[22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,39]
 for k in used:g.ldi(0,k,2);g.st(0x2e5260+4*(k-22),0)
 def rd(r,k):
  if k<22:g.ldi(r,k,2)
  else:g.ld(r,0x2e5260+4*(k-22))
 def wr(k,r):g.st(0x2e5260+4*(k-22),r)
 def cn(r,op,value):fc(12,value);f(r,r,op,12)
 def scale(r,k):
  rd(r,k+11);c(12,0);g.float_(r,r,12);cn(r,'*',1/127)
 # I4/I5 are the track pointers. Generate the rotations once per block.
 for h in (0,1):
  for b in (0,1):
   rd(0,11+4*h+b);c(12,127);g.iop(0,0,'AND',12)
   g.lsh(0,0,3);c(12,TAB+1024*b);g.iop(0,12,'+',0);g.seti(1,0)
   for j in (0,1):
    g.ldi(0,j,1);g.st(0x2e52d0+4*(h*4+2*b+j),0)
  scale(4,h*4+2);cn(4,'*',4)
  for j in range(4):
   g.fpass(0,4)
   if j:cn(0,'-',j)
   cn(0,'MAX',0);cn(0,'MIN',1);wr(40+4*h+j,0)
 scale(4,3);wr(48,4)
 # Shared MIX=0 and switch/reset paths clear all private state.
 rd(14,19);rd(15,21)
 g.e('LCNTR = 32, DO dlast UNTIL LCE;')
 g.ldpost(0,4);g.fpass(13,0)
 for h in (0,1):
  for k in range(4):g.ld(8+k,0x2e52d0+16*h+4*k)
  for j in range(4):
   n=4*h+j
   s=[22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,39]
   a,b=s[n*2:n*2+2]
   rd(3,a);rd(2,b)
   # y=k2*x+s2*z2, v=s2*x-k2*z2
   f(4,10,'*',0);f(6,11,'*',2);f(4,4,'+',6)
   f(5,11,'*',0);f(6,10,'*',2);f(5,5,'-',6)
   # z2'=k1*v+s1*z1, z1'=s1*v-k1*z1
   f(2,8,'*',5);f(6,9,'*',3);f(2,2,'+',6);wr(b,2)
   f(1,9,'*',5);f(6,8,'*',3);f(1,1,'-',6);wr(a,1)
   rd(6,40+n);f(4,4,'-',0);f(4,4,'*',6);f(0,0,'+',4)
  if not h:
   rd(6,48);f(0,0,'-',13);f(0,0,'*',6);f(0,0,'+',13)
 f(14,14,'+',15);f(0,0,'-',13);f(0,0,'*',14);f(0,0,'+',13)
 g.raw('dlast:');g.stpost(5,0)
 for k in used:g.ld(0,0x2e5260+4*(k-22));g.sti(k,2,0)
 g.jump_abs('',end,'return to shared FX')
 return asm(g,'disperse',FX)
def extended(img):
 src=inspect.getsource(fx.extra)
 assert src.count("g.jump('','capture')")==1
 # The retired kit tags remain invalid. This is the internal wire protocol only.
 src=src.replace("c(12,0x1000);cmp(0,'EQ',12,'badfx');","").replace("g.jump('','capture')",f"""c(12,5);e('COMP(R7,R12);');g.jump_abs('EQ',{sw(FX)},'Disperser')
 g.jump('','capture')""")
 original=df.kernel()
 assert bs.read_span(img,fx.BASE,len(original))==original
 prev=fx.extra
 try:
  exec(src,fx.__dict__)
  mod=df.kernel()
 finally:fx.extra=prev
 assert len(mod)<=0x200db700-fx.BASE
 sig=inst(0x1009,df.SAVE+52)
 assert mod.count(sig)==1
 end=sw(fx.BASE+mod.index(sig))
 code=pad(disp(end))
 assert len(code)<=TAB-FX
 print('dispatcher',len(original),len(mod),'disperser',len(code),'end',hex(end))
 assert len(pad(original))==len(pad(mod))
 out=bytearray(img);bs.write_span(out,fx.BASE,pad(mod))
 assert not any(lo<TAB+2048 and lo+len(raw)>FX for lo,raw in bs.load_regions(img))
 return D._finish(bytearray(bs.insert_before_final(out,bs.block(FX,code)+bs.block(TAB,coeffs()))))
if __name__=='__main__':
 out=extended(synth(data));print(len(out),1048575-len(out));(p/'final7.bin').write_bytes(out)
