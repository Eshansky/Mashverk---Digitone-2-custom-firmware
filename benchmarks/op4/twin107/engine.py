"""HW107 TWIN. 32 mono frames, signed slots, 2 fractional read heads. No storage I/O."""
from pathlib import Path
import inspect,struct,math,sys
W=Path(__file__).resolve().parent
BASE=0x200b8000
TPC=0xbdc000
RPC=TPC+0x1000
LAST=BASE+0x4000
COUNT,OFF,LEN,PG=LAST+4,LAST+8,LAST+12,LAST+16
DIR=LAST+256
RX=LAST+1024
TEMP=LAST+2048
RAM=0x86000000
TAB=BASE+0x3000
def setup():
 s=Path('scripts/op4_image.py').read_text().replace('13:8,14:9','13:8,14:9,15:10').replace(' S.tdm_tx(p,None,meter_only=True)',f' p.jump_abs("",{RPC},"TWIN RX")\n S.tdm_tx(p,None,meter_only=True)')
 (W/'op4_image.py').write_text(s)
 s=Path('scripts/op4_dsp.py').read_text()
 a=s.index('  p.iconst(12,10);p.if_(0,\'EQ\',12,lambda:hw.kernel')
 b=s.index('\n',a)
 (W/'op4_dsp.py').write_text(s[:a]+'  def upto10():\n '+s[a:b]+f'\n  p.iconst(12,11);p.if_(0,"EQ",12,lambda:p.jump_abs("",{TPC},"TWIN"),upto10,kind="i")'+s[b:])
if __name__=='__main__':setup()
import hw21_weights,op4_image as image,op4_dsp
from dnfw.perc import program as P,machines as M,live
from dnfw.sampler import machines as SM,program as S
from dnfw.image import bootstream as bs
from op4_native import assemble,dsp as D
import fast81,frame48,drum_layout as dr,diff54 as df,live77_dsp as z
def compiled(p,name,pc):
 p.emit_subs();p.raw("."+name+"..end:");p.raw("      .type "+name+".,STT_FUNC;")
 (W/(name+'.asm')).write_text(p.text())
 src,obj,_=assemble(p.text(),pc)
 (W/(name+'.asm')).write_text(src)
 print(name,len(obj))
 assert len(obj)<=8192
 return obj
def rx():
 p=z.start('twinrx')
 # Read the same 24-bit TDM framing as the original receiver. No old pool or addresses.
 src=inspect.getsource(S.tdm_rx)
 q=src[src.index('    p.ld(0, SM.TDM_PAGE)'):src.index('    def check():')]
 q=q.replace('SM.LINK_BUF','RX')
 d=dict(p=p,SM=SM,K={'pg':PG,'sum':PG+4,'bad':PG+8},RX=RX)
 exec('if True:\n'+q,d)
 done=p.label('done')
 def bail(r,cond,b):
  p.e(f'COMP(R{r}, R{b});');p.jump(cond,done)
 p.ld(8,PG);p.seti(1,8);p.ldi(0,0,1)
 p.lsh(1,0,-8);p.iconst(12,0xa56a71)
 def low():
  p.iconst(12,0xffffff);p.iop(0,0,'AND',12);p.iconst(12,0xa56a71)
  bail(0,'NE',12);d['units'](False)
 p.if_(1,'EQ',12,lambda:d['units'](True),low,kind='i')
 p.iconst(12,0);bail(11,'NE',12)
 p.ld(4,RX+255*4);p.lsh(4,4,1);p.iop(9,9,'-',4);p.lsh(9,9,16);bail(9,'NE',12)
 p.ld(4,RX+4);p.ld(8,LAST);p.inc(8);bail(4,'NE',8)
 p.ld(9,RX+8);p.ld(8,COUNT);bail(9,'NE',8)
 p.iconst(12,64);bail(9,'GE',12)
 def word(r,k):
  p.ld(0,RX+4*k);p.ld(r,RX+4*k+4);p.lsh(r,r,16);p.iop(r,r,'OR',0)
 word(10,3);word(11,5)
 p.iconst(12,240000);bail(10,'GT',12);p.iconst(12,0);bail(10,'LE',12)
 p.ld(8,OFF);bail(11,'NE',8);bail(11,'GE',10)
 p.ifz(11,'NE',lambda:(p.ld(8,LEN),bail(8,'NE',10)),lambda:p.st(LEN,10))
 p.lsh(8,9,20);p.iconst(12,RAM);p.iop(8,8,'+',12);p.lsh(0,11,2);p.iop(8,8,'+',0);p.seti(1,8)
 p.iconst(8,RX+28);p.seti(2,8)
 p.iop(7,10,'-',11);p.iconst(12,248);p.iop(7,7,'MIN',12);p.iop(11,11,'+',7)
 p.iconst(13,-31)
 def copy():
  p.ldpost(0,2);p.lsh(0,0,16);p.float_(0,0,13);p.stpost(1,0)
 p.loop_r(7,None,copy)
 def publish():
  p.lsh(8,9,2);p.iconst(12,DIR);p.iop(8,8,'+',12);p.seti(1,8);p.sti(0,1,10)
  p.inc(9);p.st(COUNT,9);p.iconst(11,0)
 p.if_(11,'EQ',10,publish,kind='i')
 p.st(OFF,11);p.ld(8,RX+4);p.st(LAST,8)
 p.place(done);p.jump_abs('',D.SMP_SW+3,'meter')
 return compiled(p,'twinrx',RPC)
def bank():
 # Rise to unity bypass at 64. LP/HP on A only. DEC is time to -60 dB.
 vals=[]
 for x in range(128):
  tau=.004*1000**(x/126)
  vals.append(math.exp(-math.log(1000)/(tau*48000)) if x<127 else 1.)
 for x in range(128):
  hz=30*(20000/30)**((x if x<=64 else x-64)/64)
  vals.append(1-math.exp(-2*math.pi*hz/48000) if x!=64 else 1.)
 return struct.pack('<256f',*vals)
def voice(ret):
 L=live.layout(sin=fast81.SINE);L.T['exp2']=fast81.EXP
 p=z.start('twin');C=L.C;f=p.fop;i=p.iop
 def cond(a,rel,b,label):
  p.e(f'COMP(R{a}, R{b});');p.jump(rel,label)
 p.ld(9,C['t']);P.t146(p,10,9);frame48.prepare(p)
 print('slots',dr.slots[:8])
 for k,slot in enumerate(dr.slots[:8]):
  frame48.fetch(p,slot);p.iconst(12,32512);i(4,4,'MIN',12)
  if k not in (0,4):p.lsh(4,4,-8)
  p.st(TEMP+k*4,4)
 def param(d,k):p.ld(d,TEMP+k*4)
 def look(d,k,base):
  param(8,k);p.lsh(8,8,2);p.iconst(12,base);i(8,8,'+',12);p.seti(1,8);p.ldi(d,0,1)
 p.ld(0,C['sbase']);p.seti(2,0)
 M.v(p,0,'on');p.iconst(12,13)
 def reset():
  p.iconst(0,0);p.sti(14,2,0);p.sti(18,2,0);M.vs(p,'on',12)
 p.if_(0,'NE',12,reset,kind='i')
 # On strike latch slot and direction. Never start in mid-note when an upload finishes.
 p.ld(0,C['trig'])
 def trigger():
  p.iconst(0,0)
  for k in (15,16,19,20,25):p.sti(k,2,0)
  for layer in range(2):
   param(8,1+layer*4);p.sti(17+4*layer,2,8)
   p.iconst(12,64);i(9,8,'-',12)
   p.ifz(9,'LT',lambda:(p.iconst(12,63),i(9,12,'-',8)))
   p.lsh(8,9,2);p.iconst(12,DIR);i(8,8,'+',12);p.seti(1,8);p.ldi(8,0,1);p.sti(14+4*layer,2,8)
   p.lsh(9,9,20);p.iconst(12,RAM);i(9,9,'+',12);p.sti(23+layer,2,9)
  p.fconst(0,1.);p.sti(22,2,0)
 p.ifz(0,'NE',trigger)
 for l in range(2):
  b=14+l*4
  skip=p.label('silent');end=p.label('end')
  p.ld(0,C['buf']);p.seti(4,0)
  p.ldi(6,b,2);p.ldi(8,b+1,2);cond(8,'GE',6,skip)
  param(4,l*4);p.iconst(12,-8);p.float_(4,4,12)
  p.ld(12,C['lev']);f(4,4,'+',12);p.fconst(12,124.);f(4,4,'-',12)
  p.fconst(12,1/12);f(4,4,'*',12);p.fconst(12,5.);f(4,4,'MIN',12)
  M.exp2(p,L,10,4)
  param(5,6)
  if not l:p.iconst(12,127);i(5,12,'-',5)
  p.iconst(12,0);p.float_(5,5,12);p.fconst(12,1/127);f(5,5,'*',12)
  if not l:
   look(14,2,TAB+512);look(15,3,TAB)
   p.ldi(4,25,2);p.ldi(13,22,2)
   param(0,2);p.iconst(12,64);i(0,0,'-',12);p.st(TEMP+40,0)
  else:
   param(14,7);p.iconst(12,64);i(14,14,'-',12)
   # Reduce pitch modulo length once per block for very short loops.
   def tiny():
    p.iconst(12,0);p.float_(15,6,12)
    wrap=p.label('wrap');p.place(wrap)
    p.if_(10,'GE',15,lambda:(f(10,10,'-',15),p.jump('',wrap)))
   p.iconst(12,32);p.if_(6,'LE',12,lambda:p.ifz(14,'GE',tiny),kind='i')
  p.ldi(11,23+l,2);p.ldi(8,b+1,2);p.ldi(9,b+2,2)
  # direction in R3; R11 is the base of the slot.
  p.ldi(3,b+3,2);p.iconst(12,64);i(3,3,'-',12)
  tail=p.label('tail');save=p.label('save')
  def sample():
   p.ipass(0,8);p.ipass(1,8);p.inc(1)
   if l:
    p.if_(1,'GE',6,lambda:p.ifz(14,'GE',lambda:p.iconst(1,0),lambda:p.ipass(1,8)),kind='i')
   else:p.if_(1,'GE',6,lambda:p.ipass(1,8),kind='i')
   def reverse():
    p.iconst(12,1);i(2,6,'-',12);i(0,2,'-',0);i(1,2,'-',1)
   p.ifz(3,'LT',reverse)
   for r in (0,1):
    p.lsh(r,r,2);i(r,11,'+',r);p.seti(1,r);p.ldi(r,0,1)
   f(1,1,'-',0);f(1,1,'*',9);f(0,0,'+',1)
   if not l:
    f(1,0,'-',4);f(1,1,'*',14);f(4,4,'+',1)
    p.ld(2,TEMP+40)
    p.ifz(2,'GT',lambda:f(0,0,'-',4),lambda:p.ifz(2,'LT',lambda:p.fpass(0,4)))
    f(0,0,'*',13);f(13,13,'*',15)
   f(0,0,'*',5)
   if l:p.ldi(1,0,4);f(0,0,'+',1)
   p.stpost(4,0)
   f(9,9,'+',10);p.trunc(0,9);i(8,8,'+',0)
   p.iconst(12,0);p.float_(0,0,12);f(9,9,'-',0)
   if l:p.if_(8,'GE',6,lambda:p.ifz(14,'GE',lambda:i(8,8,'-',6),lambda:p.jump('',tail)),kind='i')
   else:cond(8,'GE',6,tail)
  p.loop_r(7,32,sample)
  p.jump('',save);p.place(tail)
  if not l:
   p.iconst(12,1);i(7,7,'-',12);p.iconst(0,0);p.ifz(7,'GT',lambda:p.loop_r(7,None,lambda:p.stpost(4,0)))
  p.place(save)
  p.sti(b+1,2,8);p.sti(b+2,2,9)
  if not l:p.sti(25,2,4);p.sti(22,2,13)
  p.jump('',end);p.place(skip)
  if not l:p.iconst(0,0);p.loop_r(7,32,lambda:p.stpost(4,0))
  p.place(end)
 p.jump_abs('',ret,'synth output')
 return compiled(p,'twin',TPC)
def build():
 from build94 import STOCK,GAINS
 from dnfw.firmware.load import load
 import anlg96,dsp97
 assert D.PERC_SW+(BASE-D.PERC_L2_LOAD)//2==TPC
 assert 15 in op4_dsp.SLOT_COSTS
 s=inspect.getsource(P.program);assert s.count("p.iconst(12, 14)")==1;exec(s.replace("p.iconst(12, 14)","p.iconst(12, 15)"),P.__dict__)
 q=inspect.getsource(S.tdm_tx)
 q=q.replace('p.iconst(6, 0)                         # units 56',f'p.ld(6,{LAST});p.stpost(1,6);p.iconst(6,0) # units 56').replace(' - 24 - 2 * SM.GUARD_WIN_WORDS',' - 25 - 2 * SM.GUARD_WIN_WORDS')
 assert str(LAST) in q and '- 25 -' in q
 exec(q,S.__dict__)
 old=image.stream
 image.stream=lambda stock,code,*a,**kw:old(stock,anlg96.extend(code),*a,**kw)
 clean=load(STOCK.read_bytes()).container.find(7).unpack()
 data=op4_dsp.build(clean,gain_db=GAINS,out=W/'cf',shared_main=True)
 data=dsp97.image(anlg96.align_image(anlg96.hook(data)))
 obj=(W/'cf/op4-code.bin').read_bytes()
 assert obj.count(df.jump(TPC))==1 and (W/'cf/hw41/meter.bin').read_bytes().startswith(df.jump(RPC))
 ret=D.PERC_SW+obj.index(df.jump(TPC))//2+3
 print('ret',hex(ret));(W/'ret').write_text(hex(ret))
 patches={BASE:voice(ret),BASE+0x2000:rx(),TAB:bank()}
 # Extend changed segments only into their zero padding. No additional bank is touched.
 out=bytearray();hits=0;next_fill=0
 for h in bs.walk(data).blocks:
  assert h.target>=BASE+0x8000 or h.target+h.count<=BASE,(hex(h.target),hex(h.count))
  if h.target==D.SMP_L2_LOAD:
   pos=BASE
   for a,b in patches.items():
    assert a>=pos
    if a>pos:out+=bs.block(pos,flags=bs.FLAG_FILL,count=a-pos)
    bb=b.ljust((len(b)+31)&~31,b'\x00')
    out+=bs.block(a,bb);pos=a+len(bb)
   out+=bs.block(pos,flags=bs.FLAG_FILL,count=BASE+0x8000-pos);hits+=1
  if next_fill:
   assert h.target==next_fill and h.flags==bs.FLAG_FILL and not h.argument
   tail=(h.target+h.count+31)&~31
   assert tail<=(0x200b0400 if h.target<BASE else 0x200d1400)
   at=(h.target+31)&~31
   if tail>at:out+=bs.block(at,flags=bs.FLAG_FILL,count=tail-at)
   next_fill=0
  elif h.target in (D.PERC_L2_LOAD,D.SMP_L2_LOAD):
   assert not h.flags
   out+=bs.block(h.target,data[h.payload_at:h.end].ljust((h.count+31)&~31,b'\0'))
   next_fill=h.target+h.count
  else:out+=data[h.offset:h.end]
 assert hits==1
 result=D._finish(out)
 assert len(result)<=1048576
 for a,b in patches.items():assert bs.read_span(result,a,len(b))==b
 assert not any(bs.read_span(result,LAST,0x4000))
 print('DSP bytes',len(result),'remaining',1048576-len(result))
 (W/'cf/op4.bin').write_bytes(result)
if __name__=='__main__':build()
