from pathlib import Path
exec(Path(__file__).with_name('pages127.py').read_text())
from dnfw.waverider import coldfire
print('groups',[(t,call(coldfire.GROUP_FN,t)) for t in [0,6,18,4,19,20]])
assert call(coldfire.GROUP_FN,19)==call(coldfire.GROUP_FN,4)==2
page=0;t=19
u.mem_write(kit+52+222,bytes([t]));call(sy['wr_names'])
assert call(0x400c24d2,t)==1
desc=call(0x400c24ee,t,page)
ids=[rd(desc+8+4*k) for k in range(8)]
print('BUS descriptor',hex(desc),ids)
assert ids==[252,256]+[0]*6
for code in dr.ids:assert call(sy['wr_lfo_mask'],code)==(0x1e00 if code in ids else 0),code
pics=[]
for src,w in [(1,0),(8,76),(16,127)]:
 words={252:(src-1)<<11,256:w<<8};locked=[];a=render();pics.append(a)
 locked=ids[:2];b=render();assert a!=b
assert len(set(map(frozenset,pics)))==3
png('BUS135',pics,1,4)
print('BUS page, two destinations, locks and empty cells PASS')
