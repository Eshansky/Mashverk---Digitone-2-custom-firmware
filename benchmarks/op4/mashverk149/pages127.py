from lab107 import *
import layout131 as dr
grid=Path('scripts/grid25_test.py').read_text().split('frames=[]')[0]
pre=Path('scripts/preview23.py').read_text()
pre=pre[:pre.index('def fmt(')]+(y/'fmt.py').read_text()+pre[pre.index('u.mem_write(0x400005e0'):]
pre=pre.replace("Path('../benchmarks/op4/hw41/symbols.json')","(y/'cf/hw41/symbols.json')").replace('../benchmarks/op4/hw41/%08x.bin','../benchmarks/op4/mashverk149/fresh/%08x.bin')
grid=grid.replace("Path('scripts/preview23.py').read_text()","pre").replace("../builds/HW74/checks/","../benchmarks/op4/mashverk149/")
exec(grid)
from panels115 import init as start115
images=[]
t=18
u.mem_write(kit+52+222,bytes([t]));call(sy['wr_names'])
assert call(0x400c24d2,t)==3
u.mem_write(0x468a0000,(y/'directory.bin').read_bytes())
u.mem_write(0x468d3000,(y/'previews.bin').read_bytes())
vv=dr.initial[:];vv[3]=51;vv[2]=38;vv[9]=77;vv[11]=1;vv[10]=85;vv[17]=65;vv[20]=86;vv[21]=28
words={rid:v<<8 for rid,v in zip(dr.ids,vv)}
for page in range(3):
 desc=call(0x400c24ee,t,page)
 ids=[rd(desc+8+4*k) for k in range(8)]
 print('screen',page,bytes(u.mem_read(rd(desc),24)).split(bytes(1))[0],ids)
 assert ids==dr.screen[8*page:8*page+8]
 locked=[];images.append(render())
 locked=ids;assert render()!=images[-1];locked=[]
 for code in filter(bool,ids):assert call(sy['wr_lfo_mask'],code)==0x1e00
assert call(sy['wr_lfo_mask'],dr.ids[18])
png('CYCLE',images,1,4)
print('3 pages, ordered IDs, locks and masks PASS')
