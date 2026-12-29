import peq70,fast81
from op4_filter import bank
from op4_native import assemble,dsp
from dnfw.perc import program as P, live, machines as M
from dnfw.md import voice as MDV,machines as MM
from dnfw.mnm import dpro
from dnfw.image import bootstream
from op4_layout import params,extra_slots
from op4_wave import oscillator
from pathlib import Path
import struct
out=Path('../benchmarks/op4')
patch=(out/'mac.bin').read_bytes()
tables=(out/'tables.bin').read_bytes()
# Copy only OP-4's hot sine reads into unused space before the parameter tables.
sine=dsp._perc_sine()[:257*4]
assert len(sine)==257*4
size=len(dsp.objects()['perc'])
base=dsp.PERC_L2_LOAD+size-len(tables)
assert len(tables)==5376 and base%4==0
def op4(p,L,trim=1.0):
 C=L.C
 a=dsp.MNM_RENDER_DM
 def val(i):return a+4*i
 def lookup(k,j,r):
  p.ld(0,val(j));p.lsh(0,0,2);p.iconst(12,base+768+k*512)
  p.iop(0,12,'+',0);p.seti(1,0);p.ldi(r,0,1)
 def scaled(j,r,f):
  p.ld(r,val(j));p.iconst(12,0);p.float_(r,r,12);p.fconst(12,f);p.fop(r,r,'*',12)
 p.ld(9,C['t']);P.t146(p,10,9)
 import frame48
 import retrigger91
 retrigger91.prepare(p,L,2)
 for j,(slot,rid,lo,hi,top) in enumerate(params):
  frame48.fetch(p,slot)
  if slot in extra_slots:
   k=extra_slots.index(slot)
   p.iconst(12,127);p.iop(5,4,'AND',12)
   if k<4:
    p.iconst(12,9);p.iop(5,5,'MIN',12)
   else:
    p.iconst(12,64);p.xor(5,5,12,6)
   p.st(val(100+k),5)
  p.lsh(4,4,-8)
  if lo:
   p.iconst(12,lo);p.iop(4,4,'-',12);p.iconst(12,0);p.iop(4,4,'MAX',12)
  p.iconst(12,hi-lo);p.iop(4,4,'MIN',12)
  if top!=hi-lo:
   p.iconst(12,0);p.float_(4,4,12);p.fconst(12,top/(hi-lo));p.fop(4,4,'*',12)
   p.fconst(12,.5001 if slot==25 else .5);p.fop(4,4,'+',12);p.trunc(4,4)
  p.st(val(j),4)
 retrigger91.commit(p,L,[s[0] for s in params])
 p.ld(8,C['lev'])
 p.fconst(12,69);p.fop(8,8,'-',12);p.fconst(12,1/12);p.fop(8,8,'*',12)
 M.exp2(p,L,8,8);p.fconst(12,440/48000);p.fop(8,8,'*',12);p.st(val(40),8)
 # The former MnM render allocation is exclusive to OP-4. Words 0..119
 # are block-local, then 16 private voices of 56 words (x[-1], y[-1], cutoff for each operator).
 state=a+512
 assert state+16*224 <= a+dsp.MNM_RENDER_BYTES
 p.ld(9,C['t']);p.lsh(12,9,7);p.lsh(11,9,6);p.iop(12,12,'+',11);p.lsh(11,9,5);p.iop(12,12,'+',11)
 p.iconst(11,state);p.iop(12,11,'+',12);p.seti(3,12)
 M.v(p,0,'on');p.iconst(11,2)
 def fresh():
  p.iconst(4,0)
  for k in range(52):p.sti(k,3,4)
  for i in range(4):p.ld(4,val(104+i));p.sti(52+i,3,4)
  p.iconst(4,2);M.vs(p,'on',4)
 p.if_(0,'NE',11,fresh,kind='i')
 p.ldi(4,28,3)
 p.ifz(4,'EQ',lambda:(p.iconst(12,0x513da92f),p.iop(4,12,'+',9),p.sti(28,3,4)))
 # Trig envelope runs through note-off. The stock AMP controls the tail.
 p.ld(0,C['trig'])
 p.ifz(0,'NE',lambda:(p.iconst(0,0),p.sti(30,3,0),p.iconst(0,1),p.sti(31,3,0)))
 p.ld(0,val(0));p.lsh(0,0,6);p.iconst(12,base);p.iop(0,12,'+',0);p.seti(1,0)
 for k in range(16):
  p.ldi(0,k,1);p.st(val(44+k),0)
 scaled(5,4,.01);p.st(val(41),4)
 lookup(8,1,4);p.st(val(42),4)
 lookup(4,6,4);p.st(val(43),4)
 for i in range(4):
  j=8+i*8;s=i*6;b=60+10*i
  def ratio():
   lookup(1,j+1,4);p.ld(5,val(40));p.fop(4,4,'*',5);lookup(2 if i%2 else 3,4,5);p.fop(4,4,'*',5)
  p.ld(0,val(j));p.ifz(0,'EQ',ratio,lambda:lookup(0,j+1,4))
  lookup(2,j+2,5);p.fop(4,4,'*',5);p.fconst(12,.49);p.fop(4,4,'MIN',12);p.st(val(b),4)
  for n,k in enumerate([5,6]):
   lookup(5+n,j+k,4);p.ld(5,val(43));p.fop(4,4,'*',5)
   floor=struct.unpack_from('<f',tables,768+(5+n)*512)[0]
   p.fconst(12,1);p.fop(5,12,'-',5);p.fconst(12,0);p.fop(5,5,'MAX',12)
   p.fconst(12,floor);p.fop(5,5,'*',12);p.fop(4,4,'+',5)
   M.recip(p,4,4)
   if n==1:
    p.fconst(12,4.60517);p.fop(4,4,'*',12);p.fconst(12,.5);p.fop(5,4,'*',12)
    p.fconst(12,1);p.fop(5,12,'-',5);p.fop(4,4,'*',5)
   p.st(val(b+1+n),4)
  scaled(j+7,4,1/127);p.st(val(b+4),4)
  p.fconst(12,100/99);p.fop(4,4,'*',12);p.fconst(12,1/99);p.fop(4,4,'-',12);p.st(val(b+5),4)
  scaled(j+3,4,1/127);p.st(val(b+6),4)
  p.ld(0,val(2));p.iconst(12,i);p.fconst(4,0)
  p.if_(0,'EQ',12,lambda:p.ld(4,val(42)),kind='i');p.st(val(b+7),4)
  p.ld(4,val(44+i));p.ld(0,val(7));p.iconst(12,1)
  p.if_(0,'EQ',12,lambda:p.fconst(4,0),kind='i')
  p.iconst(12,2);p.if_(0,'EQ',12,lambda:(p.ld(5,val(59)),p.fop(4,4,'*',5)),kind='i')
  p.st(val(b+8),4)
  def trig():
   p.iconst(0,0)
   for k in range(1,5):p.sti(s+k,3,0)
   for k in range(3):p.sti(32+3*i+k,3,0)
   # DLY = elapsed samples before attack, sampled on trigger, exactly zero at zero.
   lookup(7,j+4,4);p.fconst(5,96);p.fop(4,4,'-',5);p.ld(5,val(43));p.fop(4,4,'*',5)
   p.fconst(5,0);p.fop(4,4,'MAX',5);p.trunc(4,4);p.sti(s+5,3,4)
   p.ld(4,val(b+8));p.sti(24+i,3,4)
   p.ld(0,val(3));p.ld(5,val(44+i))
   # PHAS still controls the base oscillators.
   def reset():p.fconst(4,0);p.sti(s,3,4)
   p.ifz(0,'EQ',reset)
   for mode,test in [(1,'NE'),(2,'EQ')]:
    p.iconst(12,mode);p.if_(0,'EQ',12,lambda:p.ifz(5,test,reset),kind='i')
   p.iconst(12,4)
   def random():
    p.ldi(4,29,3);p.iconst(12,0x6d2b79f5);p.iop(4,12,'+',4);p.sti(29,3,4)
    p.lsh(4,4,-8);p.iconst(12,-24);p.float_(4,4,12);p.sti(s,3,4)
   p.if_(0,'EQ',12,random,kind='i')
   p.iconst(4,0);p.sti(44+i,3,4);p.sti(48+i,3,4)
   p.ld(4,val(104+i));p.sti(52+i,3,4)
  p.ld(0,C['trig']);p.ifz(0,'NE',trig)
  # Slew in 2-step increments per block. The trigger takes its value immediately.
  p.ld(4,val(104+i));p.ldi(5,52+i,3)
  p.iconst(12,2);p.iop(6,12,'+',5);p.iop(4,4,'MIN',6)
  p.iop(6,5,'-',12);p.iop(4,4,'MAX',6);p.sti(52+i,3,4)
  p.lsh(12,4,3);p.lsh(5,4,2);p.iop(4,12,'+',5)
  p.iconst(12,base-len(sine)-len(bank));p.iop(4,12,'+',4);p.seti(1,4)
  for n in range(3):p.ldi(4,n,1);p.st(val(108+3*i+n),4)
 p.ld(0,C['buf']);p.seti(4,0)
 # Sine blocks with settled CENV can skip muted oscillators. Keep both
 # feedback samples, phase and ADE live, including during parameter locks.
 # Noise and CENV transitions must run the full kernel.
 p.iconst(9,0)
 for i in range(4):
  p.ld(0,val(100+i));p.iop(9,9,'OR',0)
  p.ld(0,val(68+10*i));p.ldi(1,24+i,3);p.iop(0,0,'-',1);p.iop(9,9,'OR',0)
 # FM amount and the output gate do not change within a block.
 p.ld(11,val(41));p.ldi(13,31,3)
 def body(fast):
  serial=fast=='serial'
  if not serial:p.fconst(10,0)
  for i in range(3,-1,-1):
   s=6*i;b=60+10*i
   def phase():
    p.ldi(5,s,3);p.ld(6,val(b));p.fop(6,5,'+',6);M.wrap1(p,6);p.sti(s,3,6)
   def audible():
    if serial:
     # Serial has exactly one input from the preceding iteration (D -> C -> B -> A).
     if i==3:p.fconst(4,0)
     else:p.fop(4,4,'*',11)
    else:
     p.fconst(4,0)
     for j in range(i+1,4):
      p.ldi(5,6*j+1,3);p.ld(6,val(48+3*i+j-1));p.fop(5,5,'*',6);p.fop(4,4,'+',5)
     p.fop(4,4,'*',11)
    p.ldi(5,s+1,3);p.ldi(6,s+2,3);p.sti(s+2,3,5);p.fop(5,5,'+',6)
    p.ld(6,val(b+7));p.fop(5,5,'*',6);p.fop(4,4,'+',5)
    phase()
    p.fop(4,4,'+',5)
    if fast:
     M.frac(p,4)
     M.interp(p,4,4,fast81.SINE,256-.001,256.)
    else:oscillator(p,L,i,val(100+i))
   def muted():
    p.ldi(5,s+1,3);p.sti(s+2,3,5);phase();p.fconst(4,0)
   if fast:
    p.ld(14,val(b+6));p.ifz(14,'EQ',muted,audible)
   else:audible()
   # Filter before ADE, level, feedback and routing. With OFF, a=1 and b=c=0.
   p.ldi(5,44+i,3);p.sti(44+i,3,4);p.ldi(6,48+i,3)
   p.ld(7,val(108+3*i));p.fop(4,4,'*',7)
   p.ld(7,val(109+3*i));p.fop(5,5,'*',7);p.fop(4,4,'+',5)
   p.ld(7,val(110+3*i));p.fop(6,6,'*',7);p.fop(4,4,'+',6);p.sti(48+i,3,4)
   p.ldi(5,s+3,3)
   def attack():
    p.ld(6,val(b+1));p.fop(5,5,'+',6);p.fconst(12,1)
    p.if_(5,'GE',12,lambda:(p.fconst(5,1),p.sti(s+4,3,5)))
   def decay():
    p.ld(6,val(b+5));p.fop(6,6,'-',5);p.ld(7,val(b+2));p.fop(6,6,'*',7)
    p.fop(5,5,'+',6);p.ld(6,val(b+4));p.fop(5,5,'MAX',6)
   def wait_delay():
    p.iconst(12,1);p.iop(0,0,'-',12);p.sti(s+5,3,0)
   def rising():
    p.ldi(0,s+5,3);p.ifz(0,'NE',wait_delay,attack)
   p.ldi(0,s+4,3);p.ifz(0,'EQ',rising,decay)
   p.sti(s+3,3,5)
   # Crossfade CENV selection over 2 ms as in the Mac prototype.
   if serial and i:pass
   elif fast:
    p.ldi(7,24+i,3);p.fconst(12,1)
   else:
    p.ld(6,val(b+8));p.ldi(7,24+i,3);p.fop(6,6,'-',7)
    p.fconst(12,1/96);p.fop(6,6,'MIN',12);p.fconst(12,-1/96);p.fop(6,6,'MAX',12)
    p.fop(7,7,'+',6);p.sti(24+i,3,7);p.fconst(12,1)
   if not serial or not i:
    p.fop(6,12,'-',5);p.fop(6,6,'*',7);p.fop(5,5,'+',6)
   if not fast:p.ld(14,val(b+6))
   p.fop(5,5,'*',14);p.fop(4,4,'*',5);p.sti(s+1,3,4)
   if not serial:
    p.ld(6,val(44+i));p.fop(4,4,'*',6);p.fop(10,10,'+',4)
  if serial:p.fpass(10,4)
  p.fconst(12,.25*trim);p.fop(10,10,'*',12);p.ifz(13,'EQ',lambda:p.fconst(10,0));p.stpost(4,10)
 def render(kernel):
  p.loop_r(9,32,lambda:body(kernel))
 def settled():
  p.ld(0,val(0))
  p.ifz(0,'EQ',lambda:render('serial'),lambda:render(True))
 p.ifz(9,'EQ',settled,lambda:render(False))
# One calibration for static per-slot and per-track costs. CPU Guard remains independent.
from hw21_weights import peaks as SLOT_PEAKS, weights as SLOT_COSTS

def build(stream, *, gain_db=None, out=out, shared_main=False):
 # Fold amplitude trims into existing constants, including the three OP-4 paths.
 # Old builds keep unity trims and their original output directory.
 def trim(name):
  return 1.0 if gain_db is None else 10**(gain_db[name]/20)
 import hw50_dsp as hw
 import op4_image as image
 image.md_only()
 L=live.layout(sin=fast81.SINE)
 L.T["exp2"]=fast81.EXP
 L.md.ready=None
 for key in ('hostP','zpack','_end'):L.md.T[key]=L.md.tables+image.MD.TABLE_LAYOUT[key][0]
 image.G.perc_limit=image.synth_limit
 MDV.ALL=MM.MACHINES;MDV.N_ALL=len(MDV.ALL);MDV.DELAY_ALSO=[]
 P.MNM_LEVELS=(1.,)*len(P.MNM_TYPES);dpro.build=hw.remap
 from wave_dsp import wave
 import chip_dsp,chip_layout,cz17_dsp,cz17_layout
 from dnfw.sampler import machines as sm
 def dispatch(p,L):
  p.ld(0,L.C['mnm']);p.iconst(12,2)
  def more():
   def last():
    def complex_osc():
     import west_dsp
     p.iconst(12,5)
     p.if_(0,'EQ',12,lambda:hw.kernel(p,'WEST',west_dsp.render,L,None,trim('WEST')),lambda:hw.kernel(p,'OP4',op4,L,trim('OP-4')),kind='i')
    p.iconst(12,4)
    p.if_(0,'EQ',12,lambda:hw.kernel(p,'CZ',cz17_dsp.render,L,fast81.CZ,trim('CZ PHASE')),complex_osc,kind='i')
   p.iconst(12,3)
   p.if_(0,'EQ',12,lambda:hw.kernel(p,'CHIP',chip_dsp.chip,L,base-len(sine)-len(bank)-len(chip_layout.bank),trim('CHIP')),last,kind='i')
  def synth():
   p.iconst(12,2);p.if_(0,'EQ',12,lambda:hw.kernel(p,'WAVE',wave,L,base,fast81.SINE,trim('WAVE')),more,kind='i')
  import drum_dsp as dr
  def drums():
   def other():
    p.iconst(12,7);p.if_(0,'EQ',12,lambda:hw.kernel(p,'DRUM',dr.render,L,1),lambda:hw.kernel(p,'DRUM',dr.render,L,2),kind='i')
   p.iconst(12,6);p.if_(0,'EQ',12,lambda:hw.kernel(p,'DRUM',dr.render,L,0),other,kind='i')
  import ep49_dsp,kick52
  def previous():
   p.iconst(12,9);p.if_(0,'EQ',12,lambda:ep49_dsp.render(p,L,trim('EP-73')),lambda:(p.iconst(12,6),p.if_(0,'GE',12,drums,synth,kind='i')),kind='i')
  def upto10():
   p.iconst(12,10);p.if_(0,'EQ',12,lambda:hw.kernel(p,'KICK',kick52.render,L),previous,kind='i')
  p.iconst(12,11);p.if_(0,"EQ",12,lambda:p.jump_abs("",12435456,"TWIN"),upto10,kind="i")
 old=sm.TYPES
 try:
  sm.TYPES=()
  import lpg_dsp
  code=hw.parallel(P.program(L,lpg_dsp.SW,op4=dispatch,budget_costs=SLOT_COSTS,fast=fast81))
 finally:sm.TYPES=old
 src,obj,_=assemble(code)
 print('SHARC',len(obj),len(tables),size)
 assert len(obj)+len(lpg_dsp.bank)+len(cz17_layout.bank)+len(chip_layout.bank)+len(bank)+len(sine)+len(tables)<=size
 (out/'op4.asm').write_text(src)
 (out/'op4-code.bin').write_bytes(obj)
 src,meter,_=assemble(image.meter(),dsp.SMP_SW)
 (out/'hw41/meter.asm').write_text(src)
 (out/'hw41/meter.bin').write_bytes(meter)
 table=peq70.bank+lpg_dsp.bank+cz17_layout.bank+chip_layout.bank+bank+sine+tables
 src,flt,_=assemble(lpg_dsp.program(dsp.PERC_L2_LOAD+size-len(table)+len(peq70.bank)),lpg_dsp.SW)
 (out/'hw41/lpg.asm').write_text(src)
 (out/'hw41/lpg.bin').write_bytes(flt)
 print('LPG',len(flt))
 data=image.stream(stream,obj,table,meter,flt,shared_main=shared_main)
 fast81.check(data)
 return data
if __name__=='__main__':
 from dnfw.firmware.load import load
 stock=load(Path('../firmware/Digitone_II_OS1.11.syx').read_bytes()).container.find(7).unpack()
 (out/'op4.bin').write_bytes(build(stock))
