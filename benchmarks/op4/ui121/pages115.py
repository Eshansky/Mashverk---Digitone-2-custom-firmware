from lab107 import *
import drum_layout as dr
grid=Path('scripts/grid25_test.py').read_text().split('frames=[]')[0]
pre=Path('scripts/preview23.py').read_text()
pre=pre[:pre.index('def fmt(')]+(y/'fmt.py').read_text()+pre[pre.index('u.mem_write(0x400005e0'):]
pre=pre.replace("Path('../benchmarks/op4/hw41/symbols.json')","(y/'cf/hw41/symbols.json')").replace('../benchmarks/op4/hw41/%08x.bin','../benchmarks/op4/ui121/fresh/%08x.bin')
grid=grid.replace("Path('scripts/preview23.py').read_text()","pre").replace("../builds/HW74/checks/","../benchmarks/op4/ui121/")
exec(grid)
from panels115 import init as start115
images=[]
for t in [16,17]:
 u.mem_write(kit+52+222,bytes([t]));call(sy['wr_names'])
 print('type',t,'count',call(0x400c24d2,t))
 assert call(0x400c24d2,t)==2
 words={id:v<<8 for id,v in zip(dr.ids,start115[t-16])}
 for page in range(2):
  desc=call(0x400c24ee,t,page)
  ids=[rd(desc+8+4*k) for k in range(8)]
  print('screen',page,bytes(u.mem_read(rd(desc),16)).split(bytes(1))[0],ids)
  assert ids==dr.ids[8*page:8*page+8]
  locked=[];images.append(render())
  locked=ids;assert render()!=images[-1];locked=[]
  for code in ids:assert call(sy['wr_lfo_mask'],code)==0x1e00
png('machines',images,2,4)
