"""Signed cutoff offset on the wet voice buffer, before native track sums.
Hnew/Href for one bilinear lowpass pole. Equal DC gain, no crossfeed.
Only the correction runs twice. The common filter, ENV and resonance are shared.
"""
from spread140d import *
from kernel import p
GR=SP+384
TX=SIDE+1536
COMP=0x2009c800
LUT=0x200ea000
end=0xbed4d3
def stereo():
 loc.p=p
 s=inspect.getsource(spread).replace('def spread():','def run():').replace("'base140'","'base143'")
 s=s[:s.index(' P.t146(')]+""" P.t146(g,10,8);P.half(g,6,168+2*67,10)
 # Use the same prewarped cutoff table as the voice filters. Clamp both
 # halves of the interpolated table read, including malformed packets.
 c(12,32512);i(6,6,'MIN',12);g.lsh(0,6,-8)
 g.lsh(0,0,4);c(12,0x200e7400);i(0,12,'+',0);g.seti(1,0)
 g.ldi(7,0,1);g.ldi(11,4,1);f(11,11,'-',7)
 c(12,255);i(6,6,'AND',12);c(12,-8);g.float_(6,6,12)
 f(11,11,'*',6);f(7,7,'+',11)
 # Signed 7-bit link values, +63 opens the right and closes the left.
 for v,j in ((4,0),(5,1)):
  fc(12,.5);g.e(f'COMP(F{v},F12);');g.jump('LT',f'sign{j}')
  fc(12,1);f(v,v,'-',12);g.place(f'sign{j}')
  fc(12,128/63);f(v,v,'*',12);fc(12,-1);f(v,v,'MAX',12)
 # Mirrored ratios 1 +/- .75d + .25d^2; extrema exactly 0.5 and 2.
 for d,other in ((4,13),(5,6)):
  f(2,d,'*',d);fc(12,.25);f(2,2,'*',12)
  fc(12,.75);f(3,d,'*',12)
  f(d,2,'-',3);f(other,2,'+',3)
 # TPT coefficient k = G*r/(1+G*r) for each channel.
 for v,d in ((11,13),(7,4)):
  fc(12,1);f(0,d,'+',12);f(v,0,'*',7)
  f(2,v,'+',12);g.e('F3 = RECIPS F2;');f(2,2,'*',3)
  fc(12,2);f(2,12,'-',2);f(2,2,'*',3);f(v,v,'*',2)
 fc(12,1/32);f(4,4,'-',5);f(13,13,'-',6)
 f(4,4,'*',12);f(13,13,'*',12)
 g.lsh(1,8,8);c(12,0x257ee8);i(1,12,'+',1);g.seti(1,1);g.seti(4,1)
 g.ldi(9,2,2);g.ldi(10,3,2)
 g.e('LCNTR = 32, DO end140 UNTIL LCE;')
 g.ldi(1,32,1);g.ldpost(0,1)
 f(5,5,'+',4);f(6,6,'+',13)
 for y,d,co,state in ((0,5,7,9),(1,6,11,10)):
  f(2,y,'-',state);f(2,2,'*',co)
  f(3,state,'+',2);f(state,3,'+',2)
  f(3,y,'-',3);f(3,3,'*',d);f(y,y,'+',3)
"""+s[s.index(' g.sti(32,4,1)'):]
 d=dict(globals());exec(s,d)
 return d['run']()
def comp(meter):
 # Use HW138 source verbatim for the compressor. Only tap the final
 # wet gain at a block boundary. Neither makeup nor other tracks drive GR.
 s=(p/'dsp138.py').read_text()
 s=s[s.index('def compressor():'):s.index('comp=compressor()')]
 if meter:s=s.replace(" g.jump_abs('',end,'fxreturn')",""" # Use 1 - wet*(1-gain); cap at 15 display segments. Each segment
 # represents approximately 1.5 dB. Upper bound is 22.5 dB.
 f(0,6,'*',8);fc(12,1);f(0,12,'-',0)
 fc(12,.0625);f(0,0,'MAX',12)
 c(12,0x3f800000);i(0,12,'-',0);c(12,0x00100000);i(0,12,'+',0)
 g.lsh(6,0,-21);c(12,15);i(6,6,'MIN',12);c(12,0);i(6,6,'MAX',12)
 g.lsh(10,9,1);P.half(g,5,2650,10);c(12,15);i(5,5,'AND',12)
 g.lsh(5,5,2);c(12,GR);i(5,12,'+',5);g.seti(1,5)
 g.ldi(0,0,1);i(6,6,'MAX',0);g.sti(0,1,6)
 g.jump_abs('',end,'fxreturn')""").replace("'comp138'","'comp143'")
 import disp116 as dp
 d=dict(globals(),dp=dp)
 exec(s,d);return d['compressor']()
def publish():
 # Replaces just the idle trailer zero loop after the TWIN ACK.
 # 4 words of four nibbles, then two zeros; retain the stock checksum.
 g=z.start('gr143');i=g.iop;c=g.iconst
 c(0,GR);g.seti(2,0);c(6,0);c(9,4)
 g.place('groups')
 for k in range(4):
  g.ldi(3 if k else 2,k,2);g.sti(k,2,6)
  if k:g.lsh(3,3,k*4);i(2,2,'OR',3)
 g.stpost(1,2);c(12,16);i(0,12,'+',0);g.seti(2,0)
 g.e('R9 = R9 - 1;');g.jump('NE','groups')
 g.stpost(1,6);g.stpost(1,6)
 g.jump_abs('',0xbd8121,'checksum')
 return loc.asm(g,'gr143',TX)
def install143(change,img):
 base=bs.read_span(img,SIDE,512);assert base.startswith(sidehead())
 old=base+spread()
 body=base+stereo();assert len(body)<=TX-SIDE
 body=body.ljust(TX-SIDE,b'\0')+publish()
 change(SIDE,old,body,MAP-SIDE)
 change(COMP,comp(False),comp(True),0x2009d400-COMP)
 table=b''.join(struct.pack('<f',1-math.exp(-math.tau*(52*2**(k/8))/48000)) for k in range(64))
 change(GR,table,bytes(len(table)),256)
 addr=D.SMP_L2_LOAD
 t=bs.read_span(img,addr,736)
 off=(0xbd811c-D.SMP_SW)*2
 assert t[off:off+14]==bytes.fromhex('b69399c62006bd001c81850f0f1d')
 patch=loc.jump(sw(TX));assert len(patch)==6 and patch.hex()=="3e06bf00004f"
 change(addr,t,t[:off]+patch+t[off+len(patch):],736)
