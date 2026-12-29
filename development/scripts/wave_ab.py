"""Same held-note control sequence in the two DSP images, read actual oscillator cycles."""
from wave_test import *
import sys
tag=sys.argv[1]
m=mem if tag=='hw8' else sharcldr.LoadedMemory.from_stream((out/'pre-hw8/op4.bin').read_bytes())
# use the same MD table warm-up as play(mem)
import wave_test
wave_test.mem=m
changes=[];tables=[]
for value in [*range(0,128,8),127]:
 v=w.defaults.copy()
 v[:8]=[value,70,82,64,64,0,108,36]
 v[22]=0
 changes.append(v)
def capture(state):
 def sample(j):return struct.unpack('<f',struct.pack('<I',word(state,dsp.MNM_RENDER_DM+j*4)))[0]
 assert abs(sample(0)-changes[len(tables)][0]/127)<1e-5
 tables.append([sample(k+64)*sample(39) for k in range(32)])
assert len(changes)==17
x,steps=play(m,changes[0],len(changes),changes=changes,capture=capture)
assert len(set(tuple(r) for r in tables))==17
(out/'hw8'/('base-'+tag+'.json')).write_text(json.dumps(tables))
print('17 distinct held-note cycles',tag,steps)
