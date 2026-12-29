"""WaveTone at 96 kHz, after the fixed point voice sum and before the stock decimator."""
from functools import lru_cache
from dnfw.waverider import dsp as D
from dnfw.image import bootstream as bs
from live77_dsp import start
from diff54 import jump
from op4_native import assemble
from pathlib import Path
from anlg95_cf import SLOT
OUT=Path('../benchmarks/op4/hw95')
SITE=0x1c6e82
POS=0x11400
SW=D.PERC_SW+POS//2
LOAD=D.PERC_L2_LOAD+POS
STATE=D.PERC_L2_LOAD+0x13e00
SAVE=STATE+0x100
MIX=0x266990
FRAME=0x25c48c+168+2*SLOT
OSC=0x2436a0
@lru_cache(None)
def kernel():
 p=start('anlg95')
 e=p.e;f=p.fop
 done=p.label('done');dry=p.label('dry');lo=p.label('lo')
 # I3, I5, I15, R4, R10, R13 are live at the handoff. R3, R5 are ABI-preserved.
 # R4 holds voice state + 456, no need to change I3 or the stack.
 p.iconst(2,OSC);p.iop(0,13,'-',2)
 p.iconst(2,1345);e('R1 = R0 * R2 (SSI);');p.lsh(1,1,-20)
 p.iconst(2,15);e('COMP(R1, R2);');p.jump('GT',done)
 p.iconst(2,32);e('COMP(R10, R2);');p.jump('NE',done)
 p.lsh(0,1,3);p.iconst(8,STATE);p.iop(0,8,'+',0);p.seti(2,0)
 p.iconst(2,146);e('R0 = R1 * R2 (SSI);')
 p.iconst(8,FRAME);p.iop(0,8,'+',0)
 p.iconst(2,-4);p.iop(2,0,'AND',2);p.seti(1,2)
 p.ldi(8,0,1)
 p.iconst(2,2);p.iop(0,0,'AND',2);p.jump('EQ',lo)
 p.lsh(8,8,-16)
 p.place(lo)
 p.iconst(2,65535);p.iop(8,8,'AND',2)
 p.iconst(2,32512);e('COMP(R8, R2);');p.jump('GT',dry)
 p.ldi(0,0,2);p.iop(2,0,'OR',8);p.jump('EQ',done)
 # Preserve all live registers touched here. Amount interpolates across 64 inputs.
 for r in [3,4,5,10,13]:p.st(SAVE+4*r,r)
 p.ipass(4,0)
 p.iconst(2,0);p.float_(8,8,2);p.fconst(12,1/32512);f(8,8,'*',12)
 p.sti(0,2,8)
 f(5,8,'-',4);p.fconst(12,1/64);f(5,5,'*',12)
 # Tolerances depend on voice number, never on a new random pitch.
 p.float_(1,1,2);p.fconst(12,.02);f(3,1,'*',12);p.fconst(12,3.10);f(3,3,'+',12)
 p.ldi(6,1,2)
 p.fconst(7,.00052);p.fconst(8,-.23);p.fconst(9,.60)
 p.fconst(11,.21);p.fconst(13,1.)
 p.iconst(14,-15);p.iconst(15,15);p.iconst(0,MIX);p.seti(0,0);p.seti(1,0)
 def one():
  # y = x + a*(g(x)*x - mean). Only the nonlinear difference is DC blocked.
  e('F4 = F4 + F5, R0 = DM(I0, M6);')
  p.float_(0,0,14)
  f(1,0,'*',3);e('F1 = CLIP F1 BY F13;')
  f(2,1,'*',1);f(2,13,'-',2);f(2,2,'*',2);f(2,2,'*',9)
  f(1,1,'*',11);f(2,2,'+',8);f(2,2,'+',1)
  f(2,0,'*',2);f(2,2,'-',6);f(1,2,'*',7);f(6,6,'+',1)
  f(2,2,'*',4);f(2,0,'+',2)
  e('R2 = FIX F2 BY R15;');p.stpost(1,2)
 p.loop_r(10,64,one)
 p.sti(1,2,6)
 for r in [3,4,5,10,13]:p.ld(r,SAVE+4*r)
 p.jump('',done)
 p.place(dry);p.iconst(2,0);p.sti(0,2,2);p.sti(1,2,2)
 p.place(done);p.e('NOP;')
 p.emit_subs();p.raw('.anlg95..end:');p.raw('      .type anlg95,STT_FUNC;')
 src,obj,_=assemble(p.text(),SW)
 return p.text(),obj

ORIG=bytes.fromhex('0c0f26009067')
def body():
 raw=kernel()[1]+ORIG+jump(SITE+3)
 assert LOAD+len(raw)<STATE
 return raw
def extend(code):
 assert len(code)==70012 and len(code)<POS
 return code.ljust(POS,b'\0')+body()
def hook(stream):
 val=bytearray(stream)
 assert bs.read_span(stream,D.sw_to_load(SITE),6)==ORIG
 assert bs.read_span(stream,LOAD,len(body()))==body()
 bs.write_span(val,D.sw_to_load(SITE),jump(SW))
 return bytes(val)
def patch(old):
 from build94 import STOCK,CODE_SHA,sha256,load
 import op4_image,peq70,lpg_dsp,cz17_layout,chip_layout,op4_filter
 prev=OUT.parent/'hw94'
 code=(prev/'op4-code.bin').read_bytes()
 assert sha256(code).hexdigest()==CODE_SHA and not any(bs.read_span(old,LOAD,SAVE+64-LOAD))
 clean=load(STOCK.read_bytes()).container.find(7).unpack()
 table=peq70.bank+lpg_dsp.bank+cz17_layout.bank+chip_layout.bank+op4_filter.bank+D._perc_sine()[:257*4]+(OUT.parent/'tables.bin').read_bytes()
 for file in ['op4-code.bin','hw41/meter.bin','hw41/lpg.bin']:
  (OUT/file).write_bytes((prev/file).read_bytes())
 stream=op4_image.stream(clean,extend(code),table,(prev/'hw41/meter.bin').read_bytes(),(prev/'hw41/lpg.bin').read_bytes(),shared_main=True)
 return hook(stream)
