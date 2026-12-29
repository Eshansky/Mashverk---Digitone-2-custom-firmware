"""Render actual ColdFire captions before, during and after a turn."""
from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
import drum_layout as dr
for t in dr.types:
 init(t)
 for page in [0,1]:
  for i in range(8):
   j=page*8+i
   for v in ([0,1,2,3] if j==1 else [0,1,63.99,64,127] if j==0 else [0,1,99,127]):
    words[oid[j]]=dr.raw(j,v)
    put(sy['smp_knob_code'],0)
    default=render()
    put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
    changed=render()
    cx=33+26*(i%4);cy=27 if i<4 else 0
    outside=[(x,y) for x,y in changed^default if not(abs(x-cx)<=12 and cy<=y<=cy+6)]
    assert not outside,(t,j,v,outside)
    if j!=1:assert changed!=default,(t,j,v)
    put(sy['smp_knob_at'],(rd(0x4058E8D4)-1500)&0xffffffff)
    assert render()==default
   words[oid[j]]=dr.raw(j,vals[j])
  print('Caption bounds and timeout OK',t,page,flush=True)
