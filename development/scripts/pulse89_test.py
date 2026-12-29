"""Exercise the actual pulse view, serializer and startup of the packed build."""
import sys,types
from pathlib import Path
def run(filename,mode='',extra='',prefix=None):
 cf=types.ModuleType("op4_coldfire")
 exec(Path('scripts/op4_coldfire.py').read_text().replace('HW74','HW89'),cf.__dict__)
 sys.modules['op4_coldfire']=cf
 assert cf.fw.container.find(7).unpack()==Path('../benchmarks/op4/op4.bin').read_bytes()
 sys.argv=[filename,mode]
 src=Path('scripts/'+filename+'.py').read_text().replace('OP4-HW74','OP4-HW89').replace('../builds/HW74/checks','../benchmarks/perform89')
 src=src.replace("Path('scripts/grid25_test.py').read_text()","Path('scripts/grid25_test.py').read_text().replace('HW74','HW89')")
 if prefix:src=src.split(prefix)[0]
 exec(src+'\n'+extra,{'__name__':'__main__'})
run('track_fx70_test',prefix='seen.clear()',extra="""
s=kit+52
dst=0x80060000
def depth():return get(340)
assert depth()==0 and get(337)==127
def save():
 call(env['lfo4_on_save'],dst,s)
 return bytes(u.mem_read(dst,359))
def load_sound(blob):
 u.mem_write(dst,blob);call(env['lfo4_on_load'],s,dst)
for x in [0,1,63,126,127]:
 setval(340,x);blob=save()
 setval(340,92)
 load_sound(blob)
 assert depth()==x,(x,depth())
 assert get(337)==127
 press(yes);assert depth()==x;press(no);assert depth()==x
for empty in (0xff,0):
 setval(340,127);load_sound(bytes([empty])*359)
 assert depth()==0 and get(337)==127
print('New/erased lane, actual FX view, Gate=127, Depth=0, deliberate DEP 0/1/63/126/127 PASS')
""")
run('pulse70_test')
run('track_fx70_test')
run('editor74_live')
for m in ('save','load'):run('persist70',m)
