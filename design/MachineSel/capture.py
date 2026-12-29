"""Load the existing display harness. Only draw into an emulated 128x64 canvas."""
from pathlib import Path
import json,sys
dest=Path(__file__).resolve().parent
y0=Path('../benchmarks/op4/twin112-final').resolve()
exec((y0/'ui.py').read_text().split("show('pg');press(yes)")[0])
assert file.read_bytes()==Path('../builds/HW112/DN2-HW112-OS1.11.syx').read_bytes()
def top(pts):return sorted((x,63-y) for x,y in pts)
def glyphs(text,style,xx=0,yy=10):
 p=0x8008f600
 u.mem_write(p,text.encode()+b'\0')
 u.mem_write(c+32,bytes(1024))
 call(0x4011545c,c,style,xx,yy,0,p)
 pts={(x,y) for x in range(128) for y in range(64) if rd(c+32+8*x+4*(y//32))&(1<<(31-y%32))}
 return sorted((x-xx,yy+max(j-yy for i,j in pts)-y)for x,y in pts)
screens={}
screens['bypass']=top(pixels(handler()))
press(yes)
for nm in ('bypassMenu','pulse','shift','tape','reverse'):
 screens[nm]=top(pixels(handler()))
 press(down)
press(yes);press(right);screens['reverseActive']=top(pixels(handler()))
for facekey,a in [('title',0x44507ef8),('row',0x44507ee0)]:
 screens[facekey]={s:glyphs(s,a) for s in ['BYPASS','FX','YES','SELECT FX','YES  SELECT FX','MACHINE SEL > TRACK 1','OP-4','WAVE','CHIP','CZ','CZ PHASE','WEST','EP-73','TWIN','MIDI','SYN','KICK','PERC','SNARE','METAL','PULSE GATE','FREQ SHIFT','REVERSE','TAPE','NO','SET','EXIT']}
 print(facekey,[(s,max(i for i,j in pixels1)+1,max(j for i,j in pixels1)+1)for s,pixels1 in list(screens[facekey].items())[:6]])
(dest/'native.json').write_text(json.dumps(screens,separators=(',',':')))
print('Ready',list(screens))
tmp=0x8008d000
u.mem_write(tmp,bytes(100));call(0x40115e6c,tmp,0x4028c200)
screens['bold']={s:glyphs(s,tmp)for s in ['WEST','CHIP','CZ','MIDI','SYN','FX','BYPASS']}
print('Pane',[(s,max(i for i,j in z)+1,max(j for i,j in z)+1)for s,z in screens['bold'].items()])
from dnfw import msicons as m
src1=(y0/'op4_trim.py').read_text()
exec(src1[src1.index("def icons(root):"):].split("  (root/'sampler/msicon_art.h')")[0]+"""  screens['stock']={s:m.icon(s) for s in ('CHIP','CZ','WEST')}
 finally:m.ORDER,m.TYPE_ICON,m._DRAW=prev
""")
icons(dest)
u.mem_write(c+32,bytes(1024))
call(0x401157fc,c,0x446472d0,25,36,1)
screens['wave']=top({(i,j) for i in range(128) for j in range(64) if rd(c+32+8*i+4*(j//32))&(1<<(31-j%32))})
print('wave',len(screens['wave']))
(dest/'native.json').write_text(json.dumps(screens,separators=(',',':')))
press(no)
screens['states']=[]
for a in range(5):
 press(right)
 for i in range(5):press(up)
 for i in range(a):press(down)
 press(yes)
 press(right)
 for i in range(5):press(up)
 states=[]
 for i in range(5):
  states.append(top(pixels(handler())));press(down)
 screens['states'].append(states)
 press(no)
print('FX screens',len(screens['states'])*5)
(dest/'native.json').write_text(json.dumps(screens,separators=(',',':')))
