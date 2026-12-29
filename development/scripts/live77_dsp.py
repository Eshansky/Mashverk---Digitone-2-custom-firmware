"""PERF. Voice insert after LPG/EQ, stereo performance effects on the main mix.
Only use the code padding in the synth block and recycled sampler DDR.
"""
from dnfw.perc import program as P
from dnfw.waverider import dsp as D
from dnfw.sampler.machines import MIX_BUF
from dnfw.image import bootstream
from op4_native import assemble
import math,struct,functools
import diff54 as df
import degrader89 as dg
BASE=D.PERC_L2_LOAD+0x14000
CTRL=D.PERC_SW+0xa000
FILTER=CTRL+0x400
MAIN=CTRL+0x1000
SAVE=BASE+0x3800
BRAKE=SAVE+0x80
WPOS=BRAKE+4
LAG=BRAKE+8
SPEED=BRAKE+12
WET=BRAKE+16
ACTIVE=BRAKE+20
AGE=BRAKE+24
COLOUR=SAVE+0x100
MEM=SAVE+0x200
LUT=BASE+0x4000
RING=D.SMP_POOL_DDR+0x100000
N=65536
SPAN=32768
FADE=4096
def start(name):
 p=P.Prog("emit",prefix=name,fast=True)
 p.raw(".SECTION/PM seg_pmco;");p.raw(".GLOBAL "+name+".;");p.raw(name+".:")
 return p
def finish(p,name,pc):
 p.emit_subs();p.raw("."+name+"..end:");p.raw("      .type "+name+",STT_FUNC;")
 src,obj,_=assemble(p.text(),pc)
 return obj
def control():
 p=start("pfmsg")
 done=p.label('done');reset=p.label('reset')
 for r in (1,2,3,4,12):p.st(SAVE+4*r,r)
 p.e(f"DM({SAVE+76:#x}) = I1;")
 p.e(f"DM({SAVE+80:#x}) = ASTAT;")
 dg.tick(p)
 p.ld(0,0x25ce96)
 def masked(r,s,v):p.iconst(12,v);p.iop(r,s,'AND',12)
 def clean():
  masked(0,0,0xffff0100)
 def header():
  masked(1,0,127);p.st(df.CTRL,1)
  p.lsh(1,0,-9);masked(1,1,63)
  p.lsh(2,0,-1);masked(2,2,64);p.iop(1,1,'OR',2)
  p.st(BRAKE,1);clean()
  # After two consecutive full packets, no group updates are pending.
  p.ld(2,AGE);p.ifz(2,'EQ',lambda:p.jump('',reset))
  p.iconst(2,0);p.st(AGE,2);p.jump('',done)
 masked(1,0,0x8000);p.ifz(1,'NE',header)
 def group():
  p.iconst(12,5);p.if_(1,'EQ',12,lambda:p.iconst(1,4),kind='i')
  p.lsh(1,1,4);p.iconst(12,COLOUR-16);p.iop(1,12,'+',1);p.seti(1,1)
  masked(2,0,127)
  for j,bit in enumerate((128,512,1024,2048)):
   masked(3,0,bit);p.ifz(3,'NE',lambda:p.ipass(3,2));p.sti(j,1,3)
  p.iconst(2,1);p.st(AGE,2);p.st(ACTIVE,2)
  clean();p.jump('',done)
 p.lsh(1,0,-12);masked(1,1,7)
 dg.decode(p,masked,clean,done)
 for tag in (1,2,3,5):
  p.iconst(12,tag);p.e("COMP(R1, R12);");p.jump('EQ','pf_group')
 p.iconst(1,0);p.st(BRAKE,1);p.st(AGE,1)
 masked(2,0,0xfe80);p.iconst(12,0x4400)
 def diff():
  masked(1,0,127);clean()
 p.if_(2,'EQ',12,diff,kind='i')
 p.st(df.CTRL,1)
 p.place(reset)
 p.ld(1,ACTIVE)
 def disable():
  p.iconst(2,0)
  for j in range(16):p.st(COLOUR+4*j,2)
  p.iconst(2,2);p.st(ACTIVE,2)
 p.ifz(1,'NE',disable);p.jump('',done)
 p.place('pf_group');group()
 p.place(done)
 p.e(f"ASTAT = DM({SAVE+80:#x});")
 p.e(f"I1 = DM({SAVE+76:#x});")
 for r in (1,2,3,4,12):p.ld(r,SAVE+4*r)
 p.e(f"JUMP {df.SITES[0][0]+3:#x};")
 return finish(p,"pfmsg",CTRL)

from dj79 import coeff, Q
def insert():
 p=start("pffilt");f=p.fop
 end=p.label('end');skip=p.label('skip');top=p.label('voice')
 p.ld(0,ACTIVE);p.ifz(0,'EQ',lambda:p.jump('',end))
 p.iconst(12,2)
 def cleared():
  p.iconst(0,0);p.st(ACTIVE,0)
 p.if_(0,'EQ',12,cleared,kind='i')
 p.iconst(9,0)
 p.place(top)
 def ptr(j,a,k):
  p.lsh(0,9,k);p.iconst(12,a);p.iop(0,12,'+',0);p.seti(j,0)
 ptr(1,COLOUR,2);p.ldi(10,0,1)
 ptr(3,MEM,4);p.ldi(11,2,3)
 p.iop(0,11,'OR',10);p.ifz(0,'EQ',lambda:p.jump('',skip))
 def clear():
  p.iconst(0,0)
  for j in range(4):p.sti(j,3,0)
 ptr(1,P.BUFFERS,2);p.ldi(0,0,1)
 p.ifz(0,'EQ',lambda:(clear(),p.jump('',skip)))
 p.seti(4,0);p.seti(5,0)
 # Each 4-voice group arrives every eighth block. Slew in log frequency
 # once per 32 samples and go through dry before changing filter type.
 # Do not time-stretch neutral, deselection or the first active block.
 def slew():
  p.iop(0,10,'-',11)
  p.iconst(12,1);p.iop(0,0,'MIN',12)
  p.iconst(12,-1);p.iop(0,0,'MAX',12)
  p.iop(10,11,'+',0)
 p.ifz(11,'NE',lambda:p.ifz(10,'NE',slew))
 p.ipass(6,10);p.ifz(6,'EQ',lambda:p.ipass(6,11))
 p.lsh(0,6,4);p.iconst(12,LUT);p.iop(0,12,'+',0);p.seti(1,0)
 for j in range(3):p.ldi(2+j,j,1)
 p.ldi(8,3,1);p.ifz(10,'EQ',lambda:p.iconst(8,0))
 p.ldi(7,3,3);p.sti(3,3,8)
 f(8,8,'-',7);p.fconst(12,1/32);f(8,8,'*',12)
 p.ldi(0,0,3);p.ldi(1,1,3)
 # R0 / R1 integrators, R2..4 coefficients, R7 blend, R8 step.
 p.fconst(14,1/Q)
 def samples(hp):
  p.iconst(6,255)
  def sample():
   p.e('F7 = F7 + F8, R5 = DM(I4, M6);')
   p.lsh(11,5,-23);p.iop(11,11,'AND',6)
   p.if_(11,'EQ',6,lambda:p.iconst(5,0),kind='i')
   f(11,5,'-',1);f(15,2,'*',0);f(12,3,'*',11);f(15,15,'+',12)
   f(12,3,'*',0);f(11,4,'*',11);f(11,11,'+',12);f(11,11,'+',1)
   f(0,15,'-',0);f(0,0,'+',15);f(1,11,'-',1);f(1,1,'+',11)
   if hp:
    f(12,14,'*',15);f(11,5,'-',11);f(11,11,'-',12)
   f(11,11,'-',5);f(11,11,'*',7);f(11,11,'+',5)
   p.stpost(5,11)
  p.loop_r(13,32,sample)
 p.iconst(12,64);p.if_(6,'GT',12,lambda:samples(True),lambda:samples(False),kind='i')
 for j,r in enumerate((0,1,10)):p.sti(j,3,r)
 p.ifz(10,'EQ',clear)
 # Discard both integrators at the fully dry crossover. Retain the index
 # so the first opposite-polarity block starts at 1/6 wet.
 p.iconst(12,64)
 def crossover():
  p.iconst(0,0);p.sti(0,3,0);p.sti(1,3,0)
 p.if_(10,'EQ',12,crossover,kind='i')
 p.place(skip);p.inc(9);p.iconst(12,16);p.e('COMP(R9, R12);');p.jump('LT',top)
 p.place(end);p.e(f'JUMP {D.SMP_SW:#x};')
 return finish(p,"pffilt",FILTER)


# Entry of the stock channel writer, after the main mix but before the
# 14 TDM channels and 28 extra channels are packed. The caller supplies
# R8=MIX_BUF. Leave every other pointer and the later DAC path alone.
OUTPUT_SW=0x1c244d
OUTPUT_PROLOGUE=bytes.fromhex('8715ffff78ff')  # MODIFY(I7,-136) (NW)

def brake(shared_main=False):
 # A single stereo delay line, identical phase for L/R. D is the distance
 # behind the write head in Q17.15 samples. Playback rate is 1-dD/dt.
 p=start("pfmain");f=p.fop
 end=p.label('restore');idle=p.label('idle')
 p.st(SAVE,0);p.e(f"DM({SAVE+80:#x}) = ASTAT;")
 p.ld(0,BRAKE)
 def bypass():
  p.ld(0,WET);p.ifz(0,'EQ',lambda:p.ld(0,dg.ENABLE));p.ifz(0,'EQ',lambda:p.jump('',idle));p.iconst(0,0)
 p.ifz(0,'EQ',bypass)
 for r in range(1,16):p.st(SAVE+4*r,r)
 for i in range(3):p.e(f"DM({SAVE+64+i*4:#x}) = I{i};")
 post=p.label('post')
 p.ld(7,dg.WET);p.ifz(7,'NE',lambda:p.jump('',post))
 p.ld(7,WET);p.iop(1,0,'OR',7);p.ifz(1,'EQ',lambda:p.jump('',post))
 p.ld(9,SPEED)
 def engaged():
  # Slew a full throw over 512 blocks. Exact endpoints at zero and 127.
  p.iconst(12,0);p.float_(0,0,12);p.fconst(12,32768/127);f(0,0,'*',12);p.trunc(0,0)
  p.iop(0,0,'-',9)
  p.iconst(12,64);p.iop(0,0,'MIN',12);p.iconst(12,-64);p.iop(0,0,'MAX',12)
  p.iop(9,9,'+',0)
  p.ifz(7,'EQ',lambda:p.fconst(7,1))
  p.fconst(6,1/1024);p.fconst(12,1);p.if_(7,'GE',12,lambda:p.iconst(6,0))
 def release():p.fconst(6,-1/1024)
 p.ifz(0,'NE',engaged,release)
 p.st(SPEED,9)
 p.iconst(12,32768);p.iop(10,12,'-',9);p.iconst(12,-12);p.float_(10,10,12)
 p.fconst(12,1);f(10,10,'MIN',12)
 mask=4*(N-1)
 p.iconst(11,mask)
 for ch in range(2):
  p.ld(8,LAG);p.ld(14,WPOS)
  p.iconst(15,RING+ch*N*4)
  p.iconst(12,MIX_BUF+128*ch);p.seti(0,12);p.seti(1,12)
  if ch:p.ld(7,SAVE+92)
  else:p.st(SAVE+92,7)
  def sample():
   p.e('F7 = F7 + F6, R5 = DM(I0, M6);')
   p.lsh(1,5,-23);p.iconst(12,255);p.iop(1,1,'AND',12)
   p.if_(1,'EQ',12,lambda:p.iconst(5,0),kind='i')
   p.iop(0,15,'+',14);p.seti(2,0);p.sti(0,2,5)
   # Fractional read with independent wrap on both taps. At activation
   # the only valid audio is the current sample. No read of unfilled DDR.
   p.iconst(12,32767);p.iop(4,8,'AND',12);p.iconst(12,-15);p.float_(4,4,12)
   p.lsh(0,8,-15);p.lsh(0,0,2);p.iop(0,14,'-',0)
   def read(dest):
    p.iop(1,0,'AND',11);p.iop(1,15,'+',1);p.seti(2,1);p.ldi(dest,0,2)
    def interpolate():
     p.iconst(12,4);p.iop(1,0,'-',12);p.iop(1,1,'AND',11);p.iop(1,15,'+',1)
     p.seti(2,1);p.ldi(2,0,2);f(2,2,'-',dest);f(2,2,'*',4);f(dest,dest,'+',2)
    p.ifz(4,'NE',interpolate)
   read(3)
   def move_head():
    p.iconst(12,SPAN*4);p.iop(0,12,'+',0)
    # First tap lives in F3. F12 is scratch so keep it on chip for one tap.
    p.st(SAVE+96,3);read(3);p.ld(1,SAVE+96)
    p.iconst(12,SPAN<<15);p.iop(2,8,'-',12)
    p.iconst(12,-27);p.float_(2,2,12)
    f(3,3,'-',1);f(3,3,'*',2);f(3,3,'+',1)
   p.iconst(12,SPAN<<15);p.if_(8,'GE',12,move_head,kind='i')
   f(3,3,'*',10);f(3,3,'-',5);f(3,3,'*',7);f(3,3,'+',5)
   p.stpost(1,3)
   p.iop(8,8,'+',9)
   p.iconst(12,(SPAN+FADE)<<15)
   def wrap():
    p.iconst(12,SPAN<<15);p.iop(8,8,'-',12)
   p.if_(8,'GE',12,wrap,kind='i')
   p.iconst(12,4);p.iop(14,14,'+',12);p.iop(14,14,'AND',11)
  p.loop_r(13,32,sample)
 p.st(WPOS,14);p.st(LAG,8);p.st(WET,7)
 def zero():
  p.iconst(0,0)
  for a in (LAG,SPEED,WPOS,WET):p.st(a,0)
 p.ifz(7,'EQ',zero)
 p.place(post)
 dg.process(p,BRAKE,WET,RING,N,end)
 p.place(end)
 for i in range(3):p.e(f"I{i} = DM({SAVE+64+i*4:#x});")
 for r in range(1,16):p.ld(r,SAVE+4*r)
 p.place(idle)
 p.e(f"ASTAT = DM({SAVE+80:#x});");p.ld(0,SAVE)
 # Same C call, two pushes and PC-stack return as the native main handoff.
 obj=finish(p,"pfmain",MAIN)
 if shared_main:
  # Enter with a plain jump after the native CJUMP. Keep its saved return
  # and stack intact. Two full-width NOPs retain the old block size.
  return obj+bytes(12)+OUTPUT_PROLOGUE+df.jump(OUTPUT_SW+3)
 return obj+D.PVMIX_SITE_STOCK+df.jump(D.PVMIX_SITE_SW+9)

@functools.lru_cache(None)
def parts(shared_main=False):
 return [(CTRL,control(),'Live controls'),(FILTER,insert(),'DJ filter'),(MAIN,brake(shared_main),'Stereo perform')]
def install(obj,used,shared_main=False):
 buf=bytearray(obj)
 limit=len(buf)-used
 assert BASE-D.PERC_L2_LOAD>=0 and not any(buf[BASE-D.PERC_L2_LOAD:limit])
 end=0
 for sw,data,name in parts(shared_main):
  offset=2*(sw-D.PERC_SW)
  assert end<=offset and offset+len(data)<=SAVE-D.PERC_L2_LOAD
  buf[offset:offset+len(data)]=data
  end=offset+len(data)
 tab=b''.join(struct.pack('<4f',*coeff(k)) for k in range(128))
 at=LUT-D.PERC_L2_LOAD
 assert at+len(tab)<=limit and MEM+16*16<=LUT
 buf[at:at+len(tab)]=tab
 return bytes(buf)
def hooks(data,shared_main=False):
 stereo=(OUTPUT_SW,OUTPUT_PROLOGUE,MAIN) if shared_main else (D.PVMIX_SITE_SW,D.PVMIX_SITE_STOCK,MAIN)
 for pc,old,new in [stereo,(df.SITES[0][0],df.jump(df.SW),CTRL)]:
  at=D.sw_to_load(pc)
  assert bootstream.read_span(data,at,len(old))==old
  bootstream.write_span(data,at,df.jump(new))
if __name__=='__main__':print([(hex(sw),name,len(data)) for sw,data,name in parts()])
