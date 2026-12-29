"""Full signed spread, with both types of insert, + frequent re-articulation."""
from pathlib import Path
s=Path(__file__).with_name('stack142.py').read_text().split('for t in (20,21):batch')[0]
s=s.replace('tag(j//2)|127','tag(j//2)|depth').replace('levels==127/128','levels==depth/128').replace('0x6000|((j%8)<<9)|[96,79,77,117,23,99,12,127][k]','effect|((j%8)<<9)|fxvals[k]')
exec(s)
for effect,fxvals in [(0x6000,[96,79,77,117,23,99,12,127]),(0x6080,[64,127,39,93,0,52,22,127])]:
 for t in (20,21):
  depth=63 if t==20 else 65
  print('FX',hex(effect),'SPRD target',depth if depth<=63 else depth-128)
  batch(local127,t,16)
print('PASS 16 voices with maximum signed SPRD, ACID LP, WAVEFOLD or regenerating DUB, no skips')
