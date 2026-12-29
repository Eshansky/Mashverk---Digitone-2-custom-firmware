"""Capture the device's label and popup glyph metrics in RAM only.
Invoke from development after sourcing op4-env.sh. No firmware files written.
"""
from pathlib import Path
import json
folder=Path('../design/Perform')
src=Path('scripts/live77_ui_test.py').read_text().split('def openclose():')[0]
exec(src.replace('HW77','HW79'))
put(c+20,c+1200)
def dots():
 data=u.mem_read(c+32,1024)
 return [(x,y) for y in range(64) for x in range(128) if data[8*x+(63-y)//8]&(1<<(y&7))]
def render(s,font):
 u.mem_write(c+32,bytes(1024))
 u.mem_write(0x8006a000,b'%s\0')
 u.mem_write(0x8006a100,s.encode()+b'\0')
 call(0x40115668,c,font,64,18,1,0,0,0x8006a000,0x8006a100)
 p=dots()
 assert p,s
 x=min(x for x,y in p);y=min(y for x,y in p)
 return [[a-x,b-y] for a,b in p]
small=['SYN','LEV','A01','FILT','TAIL','DUB','WASH','BRK','120.0']+[str(i) for i in range(-63,128)]+['+'+str(i) for i in range(1,64)]
big=['DJ Filter','Amp Tail','Delay Send','Reverb Send','Master Brake','PERFORM','120.0','A01','Select tracks']
d={n:render(n,0x40291760) for n in small}
d.update({'@'+n:render(n,0x40290890) for n in big})
for name in ['120.0','A01','1','SYN']:
 d['#'+name]=render(name,0x40290174)
for name in ['PERFORM','TRACKS']:
 d['#'+name]=render(name,0x4028c824)
for n in ['FILT' ,'+12','@DJ Filter','@PERFORM','@Reverb Send']:
 ps=d[n];w=max(x for x,y in ps)+1;h=max(y for x,y in ps)+1
 print(n,w,h)
 for y in range(h):print(''.join('#' if [x,y] in ps else '.' for x in range(w)))
def track(mask):
 put(state,2,mask)
 call(sy['live77_draw'],c)
 return sorted(128*y+x for x,y in dots() if y>=11)
d['included']=track(65535)
d['excluded']=track(0)
(folder/'type.json').write_text(json.dumps(d,separators=(',',':')))
