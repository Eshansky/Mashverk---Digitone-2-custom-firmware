from pathlib import Path
import sys
sys.argv.append("0")
exec(Path('scripts/snare59_dsp_test.py').read_text().split('def test(')[0])
changes=[]
for i in range(64):
 v=dr.defaults[1].copy()
 v[1]=i%4;v[5]=i*2;v[14]=127-i*2
 changes.append(v)
states=[]
def cap(st):
 value=word(st,dsp.MNM_RENDER_DM+512+4*14)
 states.append(struct.unpack('<f',struct.pack('<I',value))[0])
x,_=play(mem,changes[0],64,changes=changes,trigs=tuple(range(0,64,8)),capture=cap)
assert .1<max(map(abs,x))<1 and all(abs(v-.994**(32*(i%8+1)))<1e-4 for i,v in enumerate(states))
print('64 changing blocks, 8 retriggers PASS')
