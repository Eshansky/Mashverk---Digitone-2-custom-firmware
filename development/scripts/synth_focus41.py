"""Verify numeric focus, encoder timeout and icon animation on the packed release."""
from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
count=0
for t,n in [(7,22),(8,16),(9,40),(10,16)]:
 init(t)
 top=([127]*16+[3]+[127]*5 if t==7 else list([ch,cz,sc][t-8].top))
 for j in range(n):
  page=j//8;i=j%8;cx=33+26*(i%4);cy=27 if i<4 else 0
  states=set()
  for v in sorted(set([0,1,top[j]//2,top[j]]+([63.99] if (t==7 and j in [8,15]) or (t==10 and j==0) else []))):
   words[oid[j]]=raw(j,v)
   put(sy['smp_knob_code'],0)
   default=render()
   states.add(frozenset((x,y) for x,y in default if abs(x-cx)<=11 and cy+7<=y<=cy+25))
   put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
   changed=render()
   outside=[(x,y) for x,y in changed^default if not(abs(x-cx)<=12 and cy<=y<=cy+6)]
   assert not outside,(t,j,v,outside)
   assert changed!=default,(t,j,v)
   put(sy['smp_knob_at'],(rd(0x4058E8D4)-1500)&0xffffffff)
   assert render()==default
  assert len(states)>1,(t,j)
  words[oid[j]]=raw(j,vals[j]);count+=1
 print(t,n,'controls checked',flush=True)
print(count,'focus and animation OK')
