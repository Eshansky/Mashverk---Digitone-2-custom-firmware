"""Dedicated per-side bus filters, independent of voice records."""
from bus144 import *
FILTER144=0x200a8640
HIST144=0x200aa800
def filters144():
 sys.path.insert(1,str(p.parent/'opt124d'))
 import acid143 as ac
 loc.p=p
 g=z.start('busfilters144')
 e=g.e;f=g.fop;i=g.iop;c=g.iconst;fc=g.fconst
 # I0 = checked controls, I2 = group. Preserve the routing indices.
 g.st(META+40,9);e('R0 = I0;');g.st(META+44,0);c(0,0);g.st(META+48,0)
 g.place('side')
 g.ld(0,META+44);g.seti(0,0);g.ld(0,META+40);g.seti(2,0)
 g.ld(0,META+12);g.lsh(0,0,1);g.ld(1,META+48);g.ipass(12,0);i(0,12,'+',1)
 g.lsh(0,0,7);c(12,HIST144);i(0,12,'+',0);g.seti(3,0)
 g.ldi(7,2,2);g.lsh(1,1,7);g.ipass(12,7);i(7,12,'+',1);g.seti(4,7);g.seti(5,7)
 g.ldi(4,6,0);g.ldi(0,1,2);g.lsh(0,0,8);i(0,0,'OR',4);g.ldi(1,6,3);g.sti(6,3,0)
 e('COMP(R0,R1);');g.jump('NE','reset')
 g.ldi(1,31,3);g.inc(1);g.ld(0,META+36);e('COMP(R0,R1);');g.jump('EQ','kept')
 g.place('reset');c(0,0)
 for n in (0,1,2,3,4,5,8,9,30):g.sti(n,3,0)
 g.place('kept');g.ld(0,META+36);g.sti(31,3,0);g.sti(7,3,4)
 for r,slot in [(4,7),(5,22),(6,8)]:
  g.ldi(r,slot,0);c(12,127);i(r,r,'AND',12);c(12,0);g.float_(r,r,12)
 fc(12,1/127);f(6,6,'*',12)
 # Run the same static transfer functions as the corresponding voice filters.
 src=inspect.getsource(ac.code)
 helpers=src[src.index(' def k(n,val)'):src.index(' # Entry replaces')].replace("g.jump_abs('',sw_next,'next voice')","g.jump('','filterdone')")
 body=src[src.index(' limit(4,0,127);smooth'):src.index(' return loc115.asm')]
 body=body.replace('value(5,66,1);','').replace('value(6,68,1/127);','').replace("g.jump_abs('EQ',sw_next,'silent')","g.jump('EQ','filterdone')")
 # The two scratch registers in limit/lookup and smooth are R0,R2.
 env=dict(ac.__dict__)
 exec('def run(g,e,f,fc,i,cn,rd,wr,eq):\n'+helpers+body,env)
 def cn(reg,op,val):fc(12,val);f(reg,reg,op,12)
 def rd(r,j):g.ldi(r,j,3)
 def wr(j,r):g.sti(j,3,r)
 def eq(r,v,fn):c(12,v);g.if_(r,'EQ',12,fn,kind='i')
 env['run'](g,e,f,fc,i,cn,rd,wr,eq)
 g.place('filterdone');g.ld(0,META+48);g.inc(0);g.st(META+48,0);c(12,2);e('COMP(R0,R12);');g.jump('LT','side')
 g.ld(9,META+40);g.seti(2,9);g.ld(0,META+44);g.seti(0,0);g.ldi(7,2,2)
 g.jump_abs('',sw(CODE)+6,'return from stereo FLTR')
 loc.asm(g,'busfilters144',FILTER144)
 import optimize144
 src=optimize144.ladder((p/'busfilters144.src').read_text())
 _,raw,_=loc.assemble(src,sw(FILTER144));raw+=bytes(-len(raw)%32)
 assert len(raw)<=6592
 print('STEREO FLTR',len(raw))
 return bs.block(FILTER144,raw)+bs.block(HIST144,flags=bs.FLAG_FILL,count=1024)
