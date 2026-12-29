"""One stereo diffuser in the stock feedback branch, after its output tap."""
import struct
from dnfw.perc import program as P
from dnfw.waverider import dsp as D
from dnfw.image import bootstream
from op4_native import assemble
BASE=0x200b0400
SW=D.SMP_SW+512
STATE=0x200b1000
CTRL=STATE+128
AGE=CTRL+4
WET=CTRL+8
PTR=CTRL+16
RING=STATE+256
LENS=((97,163,293,443),(113,181,317,463))
END=RING+4*sum(map(sum,LENS))
assert END<=0x200b3400
SITES=[(0x1c2e81,bytes.fromhex('0010250096ce')),(0xb83f72,bytes.fromhex('8715fffff2ff'))]
def jump(sw):return struct.pack('<HHH',0x63e,sw>>16,sw&65535)
def entry(i,start):
 site,orig=SITES[i]
 name=['difctl','diffuse'][i]
 p=P.Prog('emit',prefix=name,fast=True)
 p.raw('.SECTION/PM seg_pmco;');p.raw('.GLOBAL '+name+'.;');p.raw(name+'.:')
 f=p.fop
 def op(r,sign,v):
  p.iconst(12,v);p.iop(r,r,sign,12)
 if i==0:
  for r in (1,2,12):p.st(STATE+4*r,r)
  p.ld(0,0x25ce96)
  p.iconst(1,0xfe80);p.iop(1,0,'AND',1);p.iconst(2,0x4400)
  def tagged():
   p.iconst(2,127);p.iop(1,0,'AND',2);op(0,'AND',0xffff0100)
  p.if_(1,'EQ',2,tagged,lambda:p.iconst(1,0),kind='i')
  p.st(CTRL,1)
  for r in (1,2,12):p.ld(r,STATE+4*r)
  p.e(f'JUMP {site+3:#x};')
 else:
  p.st(STATE,0);p.ld(0,CTRL)
  def bypass():
   p.st(AGE,0);p.st(WET,0)
  def active():
   for r in range(1,16):p.st(STATE+r*4,r)
   for j in (0,1,2):
    p.e(f'R1 = I{j};');p.st(STATE+64+j*4,1)
   p.iconst(12,0);p.float_(0,0,12);p.fconst(12,1/127);f(0,0,'*',12)
   p.ld(10,WET);f(11,0,'-',10);p.fconst(12,1/256);f(11,11,'*',12)
   # R4 holds the raw stock instance. The two filtered return blocks
   # are contiguous. Only the feedback writer sees the modified samples.
   p.ipass(14,4);op(14,'+',0x400004)
   p.fconst(13,.625);p.iconst(8,4)
   addr=RING
   for ch,lens in enumerate(LENS):
    p.seti(0,14);p.seti(2,14)
    if not ch:op(14,'+',128)
    p.ld(10,WET);p.ld(15,AGE)
    begin=addr
    for j,n in enumerate(lens):
     p.ld(4+j,PTR+16*ch+4*j)
     p.ifz(15,'EQ',lambda:p.iconst(4+j,addr))
     addr+=n*4
    def sample():
     p.ldpost(3,0);p.fpass(0,3)
     line=begin
     for j,n in enumerate(lens):
      ptr=4+j
      p.seti(1,ptr);p.ldi(1,0,1)
      p.iconst(12,n);p.if_(15,'LT',12,lambda:p.iconst(1,0),kind='i')
      # y=z-g*x ; z'=x+g*y
      f(2,0,'*',13);f(1,1,'-',2);f(2,1,'*',13);f(2,0,'+',2)
      p.e('F0 = PASS F1, DM(0, I1) = R2;')
      p.iop(ptr,8,'+',ptr);p.iconst(12,line+n*4)
      p.if_(ptr,'EQ',12,lambda:p.iconst(ptr,line),kind='i')
      line+=n*4
     f(10,10,'+',11);f(0,0,'-',3);f(0,0,'*',10);f(0,3,'+',0)
     p.stpost(2,0);p.inc(15)
    p.loop_r(9,32,sample)
    for j in range(4):p.st(PTR+16*ch+j*4,4+j)
   op(15,'MIN',512);p.st(AGE,15);p.st(WET,10)
   for j in (0,1,2):
    p.ld(1,STATE+64+j*4);p.seti(j,1)
   for r in range(1,16):p.ld(r,STATE+4*r)
  p.ifz(0,'NE',active,bypass)
  p.ld(0,STATE)
 p.emit_subs();p.raw('.'+name+'..end:');p.raw('      .type '+name+',STT_FUNC;')
 src,obj,_=assemble(p.text(),start)
 if i:obj=obj+orig+jump(site+3)
 return obj
def objects():
 a=entry(0,SW);b=entry(1,SW+len(a)//2)
 assert BASE+len(a)+len(b)+64<=STATE
 return a,b
def patch(data,objs):
 offset=SW
 for (pc,old),obj in zip(SITES,objs):
  addr=(D.l2_sw_to_load if pc>=0xb80000 else D.sw_to_load)(pc)
  assert bootstream.read_span(data,addr,6)==old
  bootstream.write_span(data,addr,jump(offset));offset+=len(obj)//2
if __name__=='__main__':print([len(x) for x in objects()])
