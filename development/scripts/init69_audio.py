"""Render actual SYN words recorded from the HW69 machine selector."""
from ana_test import h,play,mem,w,Path,json,math,load
import sys
import statistics
root=Path('../builds/HW69/checks')
data=json.loads((root/'initial.json').read_text())
dsp=load(Path('../builds/OP4-HW69-candidate.syx').read_bytes()).container.find(7).unpack()
assert dsp==Path('../benchmarks/op4/op4.bin').read_bytes()
assert Path('../benchmarks/op4/op4-code.bin').read_bytes()==Path('../backups/pre-hw69/op4-code.bin').read_bytes()
orig=h.set_mnm
def play_voice(t,n=12):
 def prepare(_,controls):
  orig(t,controls);h._half(52,100<<8)
 h.set_mnm=prepare
 w.slots=list(map(int,data[str(t)]))
 w.raw=lambda i,x:x
 values=list(data[str(t)].values())
 pcm,cycles=play(mem,values,n,off=n-3)
 rms=math.sqrt(statistics.mean(y*y for y in pcm))
 peak=max(map(abs,pcm))
 print(t,'rms',round(rms,4),'peak',round(peak,4),'steps',max(cycles),flush=True)
 assert peak>.02 and peak<1 and all(map(math.isfinite,pcm)),(t,peak)
 return pcm
if __name__=='__main__':
 for t in (5,6,7,8,9,10,11,12,13,14):play_voice(t,int(sys.argv[1]) if len(sys.argv)>1 else 12)
 print('10 SYN presets PASS')

