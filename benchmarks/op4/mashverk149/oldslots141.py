from pathlib import Path
import layout131,drum_layout
exec(Path(__file__).with_name('fresh141.py').read_text().split('for track in (0,6,15)')[0])
for machine in (17,18):
 rows={}
 for tr in range(16):
  test(tr,machine)
  for k in range(25,65):rows.setdefault(k,set()).add(read(kit+52+1163*tr+20+2*k,2)>>8)
 print('unused slots',machine,{k:list(v)[:4]for k,v in rows.items() if k not in (drum_layout.slots if machine==17 else set(layout131.slots)-{59})})
