from op4_coldfire import *
from dnfw.waverider import coldfire as cf,dsp
from dnfw.image import bootstream
from dnfw import safety
import chip_layout,ana_layout,cz17_layout,op4_filter
out=Path('../benchmarks/op4')
old={}
src=Path('scripts/op4_coldfire.py').read_text().replace('OP4-HW33-candidate.syx','HW32/DN2-MODAL-HW32-OS1.11.syx').replace('hw33/','hw32/')
exec(src,old)
addr=rd(cf.LIST_BEGIN+2)
assert (rd(cf.LIST_END+2)-addr)==44
choices=[rd(addr+4*j) for j in range(11)]
assert choices==[0,2,1,3,5,6,7,8,9,10,4]
print('Menu',choices)
blob,dest=0x80030000,0x80050000
for i in range(16):
 old['u'].mem_write(kit+52+1163*i+222,bytes([i%12,6]))
assert old['call'](0x400dde44,blob,kit,0)&255
def restore(ctx):
 ctx['u'].mem_write(blob,bytes(old['u'].mem_read(blob,10415)))
 assert ctx['call'](0x400ddc52,dest,blob)&255
 return [ctx['u'].mem_read(dest+52+1163*i+222,1)[0] for i in range(16)]
a,b=restore(old),restore(globals())
print('HW32 saved kit on HW32',a,'on HW33',b)
assert a[11]==11 and all((x==y if x!=11 else y==0) for x,y in zip(a,b))
table=ana_layout.bank+cz17_layout.bank+chip_layout.bank+op4_filter.bank+dsp._perc_sine()[:257*4]+(out/'tables.bin').read_bytes()
size=len(dsp.objects()['perc'])
for name,firm,code in [('HW32',old['fw'],Path('../backups/pre-hw33/op4-code.bin')),('HW33',fw,out/'op4-code.bin')]:
 sec=firm.container.find(7).unpack()
 program=code.read_bytes()
 gap=size-len(table)-len(program)
 assert bootstream.read_span(sec,dsp.PERC_L2_LOAD,size)==program+bytes(gap)+table
 print(name,'DSP code',len(program),'tables',len(table),'main free',gap,'instructions',gap//6,'transfer margin',safety.SHARC_MAX_UNPACKED-len(sec))
 m,cs=platform.split(firm.container.find(3).unpack())
 blocks=sorted((c.load,c.load+len(c.image)) for tag,v in cs if tag==platform.area.CODE for c in [platform.area.CodeChunk.unpack(v)])
 assert all(b<=c for (a,b),(c,d) in zip(blocks,blocks[1:]))
 print(name,'OS unpacked',len(firm.container.find(3).unpack()),'CF',[(hex(a),b-a) for a,b in blocks])
print('CPU gap',4096-128-len((out/'hw33/meter.bin').read_bytes()),'filter gap',dsp.PVMIX_L2_LOAD-0x200b3400-128-len((out/'hw33/f101.bin').read_bytes()))
