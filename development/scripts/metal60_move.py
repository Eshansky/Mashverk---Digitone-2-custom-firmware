from pathlib import Path
import sys
sys.argv.append("0")
exec(Path('scripts/metal60_test.py').read_text().split('def test(')[0])
changes=[]
for i in range(64):
 v=dr.defaults[2].copy()
 v[1]=i%4;v[12]=i*2;v[13]=i*2;v[14]=127-i*2
 changes.append(v)
states=[]
def cap(st):
 value=word(st,dsp.MNM_RENDER_DM+512+4*16)
 states.append(struct.unpack('<f',struct.pack('<I',value))[0])
x,_=play(mem,changes[0],64,changes=changes,trigs=tuple(range(0,64,8)),capture=cap)
assert .1<max(map(abs,x))<1 and len(set(states))==8 and all(abs(v)<=.035001 and v==states[i-i%8] for i,v in enumerate(states))
print('64 changing blocks, 8 retriggers PASS')
