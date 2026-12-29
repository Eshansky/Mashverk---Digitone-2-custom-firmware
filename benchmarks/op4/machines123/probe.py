from audit import *
import lpg_dsp as l, loc115, disp116 as dp
from loc115 import df,fx,inst,sw,assemble,z
import inspect
loc115.p=work
bank,=[a+b.index(l.bank) for a,b in bs.load_regions(img) if l.bank in b]
print('bank',hex(bank),'filter exit',hex(z.FILTER),hex(df.PC))
s,b,_=assemble(l.program(bank),l.SW)
(work/'origflt.asm').write_text(s)
q=bs.read_span(img,0x200b3400,len(b))
print('filter',len(b),[(i,x,y)for i,(x,y) in enumerate(zip(b,q))if x!=y][:18])
src=inspect.getsource(fx.extra).replace("c(12,0x1000);cmp(0,'EQ',12,'badfx');","").replace("g.jump('','capture')",f"""c(12,5);e('COMP(R7,R12);');g.jump_abs('EQ',{sw(dp.FX)},'Disperser')
 g.jump('','capture')""")
ns={}
exec(src,fx.__dict__)
old=df.kernel()
print('dispatch',len(old),hex(fx.BASE+len(old)),old==bs.read_span(img,fx.BASE,len(old)))
print('end',hex(sw(fx.BASE+old.index(inst(0x1009,df.SAVE+52)))))
for h in bs.walk(img).blocks:
 if 0x200b3400<=h.target<0x200b5000 or 0x200d9200<=h.target<0x200db700:print(hex(h.target),h.count,h.flags)
