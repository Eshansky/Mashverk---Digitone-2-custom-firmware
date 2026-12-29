"""Emulator candidate for WAVETONE. Retains the HW95a control protocol.
Shape each oscillator in Q15 before the stock ring/mixer, then apply a
level-dependent mixer transfer before the existing 2:1 decimator.
"""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from live77_dsp import start
from op4_native import assemble
from diff54 import jump
import anlg95 as old

OUT=old.OUT.parent/'anlg96'
PRE=0x1c6daa
POST=old.SITE
ORIG=(bytes.fromhex('3e02007827ff'),old.ORIG)
SITES=(PRE,POST)
ENTRY=(old.SW,old.SW+0x400)
STATE=old.LOAD+0x2800  # 16 x 32 bytes. Separate history per physical voice.
SAVE=old.SAVE
A,B,SLEW=1.425,.7,.38
BIAS,COMP,SAG,ENV,DC,LIMIT=.208,.735,.32,.002,.00052,.50
assert STATE==0x200d3c00 and STATE+16*32<=SAVE and SAVE+64<=0x200d4000

def decode(p,idx,done,invalid):
 # Same packed frame and physical voice numbering as HW95a. Reject a
 # nonstandard callback length before touching any state or sample.
 e=p.e;f=p.fop
 lo=p.label('lo')
 p.iconst(2,old.OSC);p.iop(0,13,'-',2)
 p.iconst(2,1345);e('R1 = R0 * R2 (SSI);');p.lsh(1,1,-20)
 p.iconst(2,15);e('COMP(R1, R2);');p.jump('GT',done)
 p.iconst(2,32);e('COMP(R10, R2);');p.jump('NE',done)
 p.lsh(0,1,5);p.iconst(8,STATE);p.iop(0,8,'+',0);p.seti(idx,0)
 p.iconst(2,146);e('R0 = R1 * R2 (SSI);')
 p.iconst(8,old.FRAME);p.iop(0,8,'+',0)
 p.iconst(2,-4);p.iop(2,0,'AND',2);p.seti(0,2)
 p.iconst(2,2);p.iop(0,0,'AND',2);p.ldi(8,0,0);p.jump('EQ',lo)
 p.lsh(8,8,-16);p.place(lo)
 p.iconst(2,65535);p.iop(8,8,'AND',2)
 p.iconst(2,32512);e('COMP(R8, R2);');p.jump('GT',invalid)
 p.ldi(0,0,idx);p.iop(2,0,'OR',8);p.jump('EQ',done)
 # Both taps read the same previous amount. Only POST commits the new one.
 p.iconst(2,0);p.float_(8,8,2);p.fconst(12,1/32512);f(8,8,'*',12)
 f(1,8,'-',0);p.fconst(12,1/64);f(1,1,'*',12)

def oscillators(p):
 # I1, I2 already hold the ring source pointers. Preserve both, and R7.
 e=p.e;f=p.fop
 e('R10 = I4;')
 p.ldi(3,1,4);p.ldi(5,2,4)
 p.ipass(4,0);p.ipass(12,1)
 p.fconst(6,B);p.fconst(9,SLEW);p.fconst(11,A)
 p.iconst(14,-15);p.iconst(15,15)
 for number,history in enumerate([3,5]):
  e(f'I0 = DM(0x{0x90+number:x}, I3);')
  e(f'I4 = DM(0x{0x90+number:x}, I3);')
  p.ipass(8,4)
  e(f'LCNTR = 64, DO oscend{number} UNTIL LCE;')
  e('F8 = F8 + F12, R0 = DM(I0, M6);')
  p.float_(0,0,14)
  e('F1 = ABS F0;')
  f(1,1,'*',6);f(1,11,'-',1);f(1,0,'*',1)
  f(1,1,'-',history);f(1,1,'*',9);f(history,history,'+',1)
  f(2,history,'-',0);f(2,2,'*',8);f(2,0,'+',2)
  e('R2 = FIX F2 BY R15;')
  p.raw(f'oscend{number}:');p.stpost(4,2)
 p.seti(4,10)
 p.iconst(0,0)
 p.sti(1,4,3);p.sti(2,4,5)

def mixer(p):
 e=p.e;f=p.fop
 p.sti(0,2,8)
 p.ipass(4,0);p.ipass(5,1)
 p.ldi(6,3,2);p.ldi(7,4,2)
 for r,c in enumerate((BIAS,COMP,SAG,ENV,DC,LIMIT),8):p.fconst(r,c)
 p.iconst(14,-15);p.iconst(15,15)
 p.iconst(0,old.MIX);p.seti(0,0);p.seti(1,0)
 e('LCNTR = 64, DO mixend UNTIL LCE;')
 e('F4 = F4 + F5, R0 = DM(I0, M6);')
 p.float_(0,0,14)
 # Bound the detector and gain reduction. The audio itself isn't hard clipped.
 e('F1 = CLIP F0 BY F13;');e('F2 = ABS F1;')
 f(3,2,'*',10);f(3,3,'-',6);f(3,3,'*',11);f(6,6,'+',3)
 f(2,2,'*',9);f(1,1,'*',8);f(2,8,'-',2);f(2,2,'+',1);f(2,2,'-',6)
 f(2,0,'*',2);f(2,2,'-',7);f(1,2,'*',12);f(7,7,'+',1)
 f(2,2,'*',4);f(2,0,'+',2)
 e('R2 = FIX F2 BY R15;')
 p.raw('mixend:');p.stpost(1,2)
 p.sti(3,2,6);p.sti(4,2,7)

@lru_cache(None)
def kernel(k):
 name=('anlg96osc','anlg96mix')[k]
 p=start(name)
 idx=(4,2)[k]
 done=p.label('done');invalid=p.label('invalid')
 decode(p,idx,done,invalid)
 regs=([3,4,5,10],[3,4,5,10,13])[k]
 for r in regs:p.st(SAVE+4*r,r)
 (oscillators,mixer)[k](p)
 for r in regs:p.ld(r,SAVE+4*r)
 if k:
  # Once the live ramp reaches zero, no history can bleed into reactivation.
  p.ldi(0,0,idx);p.iop(0,0,'OR',0);p.jump('NE',done)
 else:p.jump('',done)
 p.place(invalid);p.iconst(2,0)
 for j in range(5):p.sti(j,idx,2)
 p.place(done);p.e('NOP;')
 p.emit_subs();p.raw(f'.{name}..end:');p.raw(f'      .type {name},STT_FUNC;')
 src,obj,_=assemble(p.text(),ENTRY[k])
 return src,obj+ORIG[k]+jump(SITES[k]+3)

def extend(code):
 assert len(code)<old.POS
 data=code
 for k in (0,1):
  src,obj=kernel(k)
  adr=D.PERC_L2_LOAD+2*(ENTRY[k]-D.PERC_SW)
  assert adr==old.LOAD+2048*k
  assert D.PERC_L2_LOAD+len(data)<=adr and len(obj)<2048
  data=data.ljust(adr-D.PERC_L2_LOAD,b'\0')+obj
 assert D.PERC_L2_LOAD+len(data)<STATE
 return data

def hook(original):
 stream=bytearray(original)
 for k,site in enumerate(SITES):
  adr=D.sw_to_load(site)
  assert bs.read_span(stream,adr,6)==ORIG[k]
  assert bs.read_span(stream,D.PERC_L2_LOAD+2*(ENTRY[k]-D.PERC_SW),len(kernel(k)[1]))==kernel(k)[1]
  bs.write_span(stream,adr,jump(ENTRY[k]))
 assert not any(bs.read_span(stream,STATE,1024))
 return bytes(stream)

def build():
 from build94 import STOCK,CODE_SHA,load
 import op4_image,peq70,lpg_dsp,cz17_layout,chip_layout,op4_filter
 base=OUT.parent/'hw94'
 code=(base/'op4-code.bin').read_bytes()
 assert sha256(code).hexdigest()==CODE_SHA and len(code)<old.POS
 clean=load(STOCK.read_bytes()).container.find(7).unpack()
 ref=(OUT.parent/'hw95a/op4.bin').read_bytes()
 assert ref==load(Path('../builds/HW95a/DN2-HW95a-OS1.11.syx').read_bytes()).container.find(7).unpack()
 assert not any(bs.read_span(ref,old.LOAD+len(old.body()),SAVE+64-old.LOAD-len(old.body())))
 table=peq70.bank+lpg_dsp.bank+cz17_layout.bank+chip_layout.bank+op4_filter.bank+D._perc_sine()[:257*4]+(OUT.parent/'tables.bin').read_bytes()
 for k,filename in enumerate(('osc.asm','mix.asm')):
  (OUT/filename).write_text(kernel(k)[0])
 stream=hook(op4_image.stream(clean,extend(code),table,(base/'hw41/meter.bin').read_bytes(),(base/'hw41/lpg.bin').read_bytes(),shared_main=True))
 (OUT/'op4.bin').write_bytes(stream)
 print('Emulator only',len(stream),sha256(stream).hexdigest())
if __name__=='__main__':build()

def align_image(data):
 """Move zero bytes from the following FILL into each ANLG code block.
    All loaded bytes (including padding) and the order of writes are preserved.
 """
 out=bytearray()
 blocks=bs.walk(data).blocks
 pairs=[]
 j=0
 while j<len(blocks):
  h=blocks[j]
  if h.target not in (old.LOAD,old.LOAD+2048):
   out.extend(data[h.offset:h.end])
   j+=1
   continue
  fill=blocks[j+1]
  assert not h.flags and h.has_payload and h.argument==0 and h.target%32==0
  assert fill.flags==bs.FLAG_FILL and fill.argument==0 and fill.target==h.target+h.count
  pad=(-h.count)%32
  assert 0<pad<fill.count and (fill.count-pad)%32==0
  out.extend(bs.block(h.target,data[h.payload_at:h.end]+bytes(pad)))
  out.extend(bs.block(fill.target+pad,flags=bs.FLAG_FILL,count=fill.count-pad))
  pairs.append((h.target,h.count,fill.count,pad))
  j+=2
 assert len(pairs)==2
 result=D._finish(out)
 assert len(bs.walk(result).blocks)==len(blocks)
 for addr,n,m,pad in pairs:
  assert bs.read_span(data,addr,n+m)==bs.read_span(result,addr,n+m)
  print('L2',hex(addr),'code block',n,'->',n+pad,'fill',m,'->',m-pad)
 return result
