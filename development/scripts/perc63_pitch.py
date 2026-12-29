import sys
from pathlib import Path
sys.argv.append("3")
exec(Path('scripts/perc63_test.py').read_text().split('def test(')[0])
v=dr.defaults[0].copy()
v[1]=3;v[0]=100;v[3]=0;v[5]=64;v[7]=v[8]=v[12]=0;v[14]=127
trace=[]
def cap(st):
 def f(i):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+512+4*i)))[0]
 trace.append((f(0),f(3)))
x,_=play(mem,v,10,capture=cap)
for a,b in trace:
 assert abs((a-2*b+.5)%1-.5)<.0001,(a,b)
print('SUB octave PASS',trace[-1])
