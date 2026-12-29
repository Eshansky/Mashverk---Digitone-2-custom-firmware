from layout114 import *
import fast81 as ft,dsp97 as df,dsp100 as fx,live77_dsp as z
from dnfw.perc import guard as G
from op4_native import assemble
p=Path(__file__).parent
data=(p/'fx7.bin').read_bytes()
lo=0x200c0000
blob=bs.read_span(data,lo,0x11220)
def sw(a):return D.L2_SW+(a-D.L2_LOAD)//2
def asm(g,name='test',adr=0x200a8000):
 g.emit_subs();g.raw("."+name+"..end:");g.raw("      .type "+name+".,STT_FUNC;")
 (p/(name+'.src')).write_text(g.text())
 src,obj,off=assemble(g.text(),sw(adr))
 (p/(name+'.asm')).write_text(src)
 return obj
def find(t):
 out=[];i=-6
 while (i:=blob.find(t,i+6))>=0:out.append(hex(sw(lo+i)))
 return out
if __name__=='__main__':
 g=z.start('test')
 for k in [15,11,17]:g.iconst(12,k);g.e('COMP(R2,R12);')
 g.iconst(12,ft.COST);g.iconst(12,11);g.e('COMP(R0,R12);')
 a=asm(g)
 print('test',a.hex())
 print('cmp 15',find(a[:6]),'cost',find(a[18:24]),'cmp 11',find(a[-6:]))
 print('dispatch',blob[(0xbe12bf-sw(lo))*2-48:(0xbe12bf-sw(lo))*2+24].hex(), 'twin',find(jump(0xbdc000)))
 for addr in (D.LOOKUP16_DM,ft.COST):
  print('dm',hex(addr),hex(D.dm_to_load(addr)),struct.unpack('<21I',bs.read_span(data,D.dm_to_load(addr),84)))
 print({k:hex(v) for k,v in vars(G).items() if k.isupper() and isinstance(v,int) and ('TABLE' in k or 'BASE' in k)})
 fxcode=df.kernel()
 print('fx',len(fxcode),fxcode==bs.read_span(data,fx.BASE,len(fxcode)))
 from dnfw.perc import costs as C
 print(C.MNM_BASE,hex(D.WORST_DDR), struct.unpack('<18I',bs.read_span(data,D.WORST_DDR+C.MNM_BASE*4,72)))
