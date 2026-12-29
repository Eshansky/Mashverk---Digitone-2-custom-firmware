"""Three per-voice filters after the stock synth. Reuse the FLTR ADSR, note
tracking, delay and reset. I3 holds 32 words, including the class marker at 7."""
from inserts124 import *
import lpg_dsp as l
from dnfw.perc import program as P,machines as M
from dnfw.waverider import dsp as D
def make_table():
 vowels=[(800,1150,2900),(485,1830,2550),(280,2250,3050),(520,820,2400),(295,620,2250)]
 table=bytearray()
 for n in range(128):
  x=n*4/127;j=min(3,int(x));u=x-j
  o=[14*(math.log2(a/32)*(1-u)+math.log2(b/32)*u) for a,b in zip(vowels[j],vowels[j+1])]
  h=32*2**(n/14)
  table+=struct.pack('<4f',math.tan(math.pi*h/48000),*o)
 return bytes(table)
def code(bank):
 g=z.start('filters123');p=g;e=g.e;f=g.fop;fc=g.fconst;i=g.iop
 sw_next=0xbda195
 declare=inspect.getsource(l.program)
 declare=declare[declare.index(' def c('):declare.index(' def gate():')]
 # Inline the existing envelope calculation without moving the active LPG code.
 namespace=dict(globals(),p=g,f=f,bank=bank)
 exec('if True:\n'+declare,namespace)
 cn,rd,wr,eq,index,value,env=[namespace[k] for k in ('c','read','save','eq','index','value','env')]
 def k(n,val):g.iconst(n,val)
 def op(a,b,x,d):f(a,b,x,d)
 def intbranch(reg,comp,val,lab):
  k(12,val);e(f'COMP(R{reg},R12);');g.jump(comp,lab)
 def back():g.jump_abs('',sw_next,'next voice')
 def limit(r,lo,hi):cn(r,'MAX',lo);cn(r,'MIN',hi)
 def one_over(n):
  e(f'F11 = RECIPS F{n};');f(n,n,'*',11);fc(12,2);f(n,12,'-',n);f(n,n,'*',11)
 def lookup(n,offset=0):
  # Linear interpolation of the prewarped pitch scale including the last interval.
  limit(n,0,126.999);g.trunc(0,n);k(12,0);g.float_(1,0,12);f(1,n,'-',1)
  g.lsh(0,0,4);k(12,FTAB);i(0,12,'+',0);g.seti(1,0)
  g.ldi(n,offset,1);g.ldi(2,offset+4,1);f(2,2,'-',n);f(2,1,'*',2);f(n,n,'+',2)
 def smooth(n,slot):
  rd(0,30)
  def move():
   rd(2,slot);f(n,n,'-',2);cn(n,'*',.22);f(n,n,'+',2)
  g.ifz(0,'NE',move);wr(slot,n)
 def input_sample():
  import opt101
  opt101.audio(g);fc(0,4);e('F5 = CLIP F5 BY F0;')
 def out(n):
  limit(n,-4,4);g.stpost(5,n)
 # Entry replaces the former bypass operation; LPG and EQ are already selected.
 intbranch(4,'LT',8,'old');intbranch(4,'LE',10,'custom')
 g.place('old');k(4,0);wr(7,4);back()
 g.place('custom')
 rd(5,7)
 def clear():
  k(0,0)
  for h in [0,1,2,3,4,5,6,8,9,30]:wr(h,0)
  wr(7,4)
 g.if_(4,'NE',5,clear,kind='i')
 index(P.BUFFERS,2);g.seti(1,0);g.ldi(0,0,1);g.ifz(0,'EQ',back)
 g.seti(4,0);g.seti(5,0)
 P.t146(g,10,9);env()
 value(5,69,1);cn(5,'-',64);cn(5,'*',1.25);f(4,4,'*',5)
 value(5,67,1);f(4,4,'+',5)
 value(6,79,.01);cn(6,'MIN',1)
 g.lsh(11,9,1);P.half(g,5,2,11);k(12,-8);g.float_(5,5,12);cn(5,'MIN',127)
 cn(5,'-',60);cn(5,'*',14/12);f(5,5,'*',6);f(4,4,'+',5)
 limit(4,0,127);smooth(4,11);value(5,66,1);smooth(5,12);value(6,68,1/127);smooth(6,13)
 k(0,1);wr(30,0);rd(0,7);intbranch(0,'EQ',10,'acid')
 # Parallel trapezoidal SVFs. 2 states per band, indexed at 0,2,8.
 # Width k and g per band vary only at a block boundary.
 fc(12,1);f(6,12,'-',6);f(6,6,'*',6);cn(6,'*',.86);cn(6,'+',.047);wr(14,6)
 intbranch(0,'EQ',9,'dual')
 cn(5,'-',64);cn(5,'*',-.21875)
 for band in range(3):
  rd(4,11);lookup(4,band+1);f(4,4,'+',5);wr(15+band,4)
 g.jump('','prepare')
 g.place('dual')
 wr(15,4);cn(5,'*',28/127);f(4,4,'+',5);wr(16,4)
 g.place('prepare')
 def coeff(j):
  n=18+3*j;rd(4,15+j);lookup(4);wr(n,4)
  rd(3,14);f(3,3,'+',4);wr(n+1,3)
  f(3,3,'*',4);cn(3,'+',1);one_over(3);wr(n+2,3)
 for j in range(2):coeff(j)
 rd(0,7);eq(0,8,lambda:coeff(2))
 def resonators(count):
  rd(14,14)
  # Keep broad settings close to unity. Boost narrow bands less than 1/k.
  fc(12,-1.65 if count==3 else -.48);f(0,14,'*',12)
  cn(0,'+',2.55 if count==3 else 1.39);f(14,14,'*',0)

  for j in range(count):
   h=0 if j==0 else 2 if j==1 else 8
   rd(6+2*j,h);rd(7+2*j,h+1)
  # R9 is also the physical lane. Save it while band two uses F9.
  # g is used twice in each SVF. Keep the first two g values live.
  rd(4,18);rd(15,21)
  if count==2:rd(10,19);rd(11,22)
  def process():
   input_sample();fc(13,0)
   for j in range(count):
    a=6+2*j;b=a+1;n=18+3*j
    if count!=2:rd(1,n+1)
    f(1,a,'*',10+j if count==2 else 1);f(2,5,'-',b);f(2,2,'-',1);rd(1,n+2)
    f(2,2,'*',1)
    if j==2:rd(0,n)
    coef=(4,15,0)[j];f(2,2,'*',coef);f(3,a,'+',2);f(a,3,'+',2)
    f(2,3,'*',coef);f(b,b,'+',2);f(b,b,'+',2)
    if j==2:cn(3,'*',.48)
    f(13,13,'+',3)
   f(13,13,'*',14);cn(13,'*',1.23 if count==3 else .94)
   if count==2:cn(5,'*',.49);f(13,13,'+',5)
   fc(12,.98);e('F13 = CLIP F13 BY F12;');g.raw(f'resend{count}:');g.stpost(5,13)
  e(f'LCNTR = 32, DO resend{count} UNTIL LCE;');process()
  for j in range(count):
   h=0 if j==0 else 2 if j==1 else 8
   wr(h,6+2*j);wr(h+1,7+2*j)
  rd(9,29);back()
 wr(29,9);rd(0,7);intbranch(0,'EQ',9,'two')
 resonators(3)
 g.place('two');resonators(2)
 g.place('acid')
 # Zero-delay feedback around four TPT one-poles. G=g/(1+g).
 # Clip the solved ladder input smoothly. Feedback stays below self-oscillation.
 lookup(4);fc(12,1);f(7,4,'+',12);one_over(7)
 f(4,4,'*',7);cn(6,'*',3.965)
 cn(5,'*',7/127);cn(5,'+',1);f(8,4,'*',4);f(8,8,'*',8);f(8,8,'*',6);cn(8,'+',1);one_over(8)
 f(10,6,'*',7)
 # moderate drive compensation and bass makeup
 fc(12,.18);f(7,5,'*',12);cn(7,'+',.82);one_over(7)
 # Restore bass with RES, taper compensation as drive rises.
 fc(12,-.29);f(11,5,'*',12);cn(11,'+',1.29);cn(11,'MAX',.26)
 f(11,6,'*',11);cn(11,'+',1);f(11,11,'*',7);wr(28,11)
 wr(27,5)
 # opt101.audio uses R0 to sanitize the exponent, so the first state lives in F13.
 stages=(13,1,2,3)
 for j,t in enumerate(stages):rd(t,j)
 # A freshly allocated, silent voice has no ladder tail. Keep the entire
 # control path (including ADSR, smoothing, coefficients and class) above.
 # Skip only the fixed point +0 in every state and every sample, no epsilon.
 # I4 reads the same buffer I5 overwrites. Negative zero or NaN falls through.
 i(0,13,'OR',1);i(0,0,'OR',2);i(0,0,'OR',3);g.jump('NE','running')
 g.ldi(5,0,4)
 for j in range(1,32):
  e(f'R0 = R0 OR R5, R5 = DM({j}, I4);')
 i(0,0,'OR',5);g.jump_abs('EQ',sw_next,'silent')
 g.place('running')
 rd(7,27);rd(14,28);g.fpass(15,7);cn(15,'-',1);cn(15,'*',.052);cn(15,'MIN',.23);rd(0,13);cn(0,'*',.058);f(15,15,'MAX',0)
 def ladder():
  input_sample();f(5,5,'*',7)
  f(6,13,'*',4);f(6,6,'+',1);f(6,6,'*',4);f(6,6,'+',2);f(6,6,'*',4);f(6,6,'+',3)
  f(6,6,'*',10);f(5,5,'-',6);f(5,5,'*',8)
  f(6,5,'*',5);f(6,6,'*',15);cn(6,'+',1)
  one_over(6);f(5,5,'*',6)
  for j in stages:
   f(6,5,'-',j);f(6,6,'*',4);f(5,j,'+',6);f(j,5,'+',6)
  f(5,5,'*',14);fc(0,.98);e('F5 = CLIP F5 BY F0;');g.raw('acidlast:');g.stpost(5,5)
 e('LCNTR = 32, DO acidlast UNTIL LCE;');ladder()
 for j,t in enumerate(stages):wr(j,t)
 back()
 return loc115.asm(g,'filters123',FILTER)
def install(base):
 bank,=[a+b.index(l.bank) for a,b in bs.load_regions(base) if l.bank in b]
 source=inspect.getsource(l.program)
 def assemble_filter(src):
  scope=vars(l).copy();exec(src,scope)
  s,obj,_=assemble(scope['program'](bank),l.SW)
  assert obj.count(loc115.jump(z.FILTER))==1
  return obj.replace(loc115.jump(z.FILTER),loc115.jump(df.PC))
 before=assemble_filter(source)
 source=source.replace("def bypass():p.iconst(4,0);save(7,4);p.jump('',skip)",f"def bypass():p.jump_abs('',{sw(FILTER)},'newfilters');p.iconst(4,0);save(7,4)")
 after=assemble_filter(source)
 assert len(before)==len(after)
 assert bs.read_span(base,0x200b3400,len(before))==before
 print('filter redirect',len(before),len(after))
 out=bytearray(base);bs.write_span(out,0x200b3400,after)
 return bytes(out),{FTAB:make_table(),FILTER:code(bank)}
if __name__=='__main__':
 o,c=install(img)
 for a,b in c.items():print(hex(a),len(b))
