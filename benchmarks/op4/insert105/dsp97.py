import dsp100 as fx
"""FREQ SHIFT. SHARC per-voice insert between FLTR and PERFORM.
Two quadrature chains with 12 first-order all-pass sections in total.
"""
from pathlib import Path
import struct,math
from dnfw.image import bootstream as bs
import live77_dsp as z, diff54 as df
from tuning import freq
D=z.D
BASE=0x200d2000
PC=D.PERC_SW+(BASE-D.PERC_L2_LOAD)//2
TAB=BASE+0x900
STATE=BASE+0x1200
SAVE=STATE+0x400
AP=(-.998685359954834,-.9952118396759033,-.9886919260025024,-.9750921726226807,-.9463015794754028,-.8864659667015076,-.7680115699768066,-.5549384355545044,-.2298646718263626,.16275574266910553,.533867359161377,.8462236523628235)
def kernel():
 g=z.start('ssb97')
 e=g.e;f=g.fop
 def mask(d,s,k):g.iconst(12,k);g.iop(d,s,'AND',12)
 def ptr(i,addr,shift):
  g.lsh(0,9,shift);g.iconst(12,addr);g.iop(0,12,'+',0);g.seti(i,0)
 saved=['I0','I3','R3','R4','R5','I1','I2','I4','I5']
 for k,reg in enumerate(saved):e(f'DM({SAVE+4*k:#x}) = {reg};')
 g.iconst(9,0);g.place('voice')
 # low and high halfword alternate, incoming word 0x8000 | mix << 8 | range << 7 | index.
 g.iconst(12,146);e('R1 = R9 * R12 (SSI);')
 g.iconst(12,0x25c48c+298);g.iop(1,12,'+',1)
 mask(0,1,-4);g.seti(1,0);g.ldi(0,0,1);mask(2,1,2)
 g.ifz(2,'NE',lambda:g.lsh(0,0,-16))
 mask(1,0,65535)
 ptr(2,STATE,6)
 g.ldi(11,15,2)
 g.iconst(12,16384);e('COMP(R1,R12);');g.jump('LT','legacy')
 g.iconst(12,32768);e('COMP(R1,R12);');g.jump('GE','legacy')
 g.iconst(0,0);g.sti(15,2,0)
 ptr(2,fx.STATE,8);g.jump('','newfx')
 g.place('legacy')
 ptr(3,fx.STATE,8);g.iconst(0,0);g.sti(0,3,0)
 g.iconst(12,32768);e('COMP(R1,R12);');g.jump('LT','clear')
 mask(2,1,127);g.iconst(12,127);e('COMP(R2,R12);');g.jump('EQ','clear')
 g.lsh(4,1,-8);mask(4,4,127)
 g.iconst(12,63);g.if_(2,'EQ',12,lambda:g.iconst(4,0),kind='i')
 g.iop(0,11,'OR',4);g.jump('EQ','next')
 ptr(1,z.P.BUFFERS,2);g.ldi(0,0,1);g.ifz(0,'EQ',lambda:g.jump('','clear'))
 g.seti(4,0);g.seti(5,0)
 import opt102
 opt102.shift(g,AP,SAVE,TAB)
 # One Newton step per block keeps the oscillator at unit magnitude.
 f(0,6,'*',6);f(1,7,'*',7);f(0,0,'+',1)
 g.fconst(12,.5);f(0,0,'*',12);g.fconst(12,1.5);f(0,12,'-',0)
 f(6,6,'*',0);f(7,7,'*',0)
 g.sti(12,2,6);g.sti(13,2,7)
 g.ldi(0,14,2);g.sti(15,2,0)
 g.jump('','next')
 g.place('clear');g.ifz(11,'EQ',lambda:g.jump('','next'))
 g.iconst(0,0);g.sti(15,2,0)
 g.place('next');g.inc(9);g.iconst(12,16);e('COMP(R9,R12);');g.jump('LT','voice')
 for k,reg in enumerate(saved):e(f'{reg} = DM({SAVE+4*k:#x});')
 e(f'JUMP {z.FILTER:#x};')
 fx.extra(g,SAVE)
 return z.finish(g,'ssb97',PC+(fx.BASE-BASE)//2)
def image(original):
 complete=kernel()
 code=df.jump(PC+(fx.BASE-BASE)//2)
 tab=b''.join(struct.pack('<ff',math.cos(x),math.sin(x)) for x in [2*math.pi*freq(i)/48000 for i in range(256)])
 print('FREQ SHIFT kernel',len(code),'table',len(tab),'phase history',16*64,'entry',hex(PC))
 assert BASE+len(code)<=TAB and TAB+len(tab)<=STATE and SAVE+320<=0x200d3c00
 blob=code+bytes(TAB-BASE-len(code))+tab
 old=df.jump(z.FILTER)
 assert original.count(old)==1
 site=original.index(old)
 raw=bytearray(original)
 assert any(h.target==0x200b3400 and h.payload_at+0xf3e==site for h in bs.walk(original).blocks)
 raw[site:site+6]=df.jump(PC)
 out=bytearray();hits=0
 for h in bs.walk(bytes(raw)).blocks:
  if h.target==0x200d1e00:
   assert h.count==0x2200 and h.flags==bs.FLAG_FILL and not h.argument
   out+=bs.block(h.target,flags=bs.FLAG_FILL,count=BASE-h.target)
   out+=bs.block(BASE,blob)
   out+=bs.block(BASE+len(blob),flags=bs.FLAG_FILL,count=0x200d4000-BASE-len(blob))
   hits+=1
  else:out+=raw[h.offset:h.end]
 result=D._finish(bytearray(fx.install(bytes(out),complete)))
 assert hits==1 and not any(bs.read_span(result,STATE,0x200d4000-STATE))
 assert bs.read_span(result,BASE,len(blob))==blob
 assert all(not ((h.target|h.count)&31) for h in bs.walk(result).blocks if 0x200d1400<=h.target<0x200d4000)
 return result
if __name__=='__main__':
 root=Path(__file__).resolve().parent
 (root/'cf/op4.bin').write_bytes(image((root.parent/'hw96/op4.bin').read_bytes()))
