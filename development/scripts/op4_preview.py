"""Preview actual ColdFire pixel & label calls with a stand-in font and header."""
import json
from pathlib import Path
src=Path('../benchmarks/op4/hw5')
screens=json.loads((src/'screens.json').read_text())
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1610" viewBox="0 0 1000 1610"><rect width="100%" height="100%" fill="#11171d"/><g fill="#e1faf9" font-family="monospace"><text x="40" y="46" font-size="25">OP-4   /   HW5</text><text x="960" y="46" text-anchor="end" font-size="16">Эскиз экранов · шрифт и шапка условные</text>']
for n,i in enumerate([0,12,20,17,18,19,1,2,3,4,5,6,7,8,9,10,11]):
 r=screens[i];x=32+n%3*319;y=78+n//3*251
 page=['GLOBAL','A','B','C','D','WAVE'][r['page']]
 title='ALGO '+str(i+1) if i<12 else ("OP "+page if i not in (17,18,19) else "WAVE   "+str(i-16))
 s.append(f'<g transform="translate({x} {y})"><text x="0" y="22" font-size="17">{title}</text><g transform="translate(0 42) scale(2.28)" fill="#b2f6f2"><rect width="128" height="64" rx="3" fill="#192b34"/><rect x="2" y="1" width="124" height="8" fill="#95dddc"/><text x="5" y="7" font-size="6" fill="#15242a">OP-4 {page}</text><text x="3" y="27" font-size="5">SYN</text><text x="5" y="36" font-size="7">{r["page"]+1}</text>')
 s.append('<path d="'+''.join(f'M{x} {63-y}h1v1h-1Z' for x,y in r['pixels'])+'"/>')
 for xx,yy,t in r['labels']:
  s.append(f'<text x="{xx+.5}" y="{63-yy}" font-weight="bold" font-size="6.1" text-anchor="middle">{t}</text>')
 s.append('</g></g>')
s.append('</g></svg>')
Path('../builds/HW5/OP4-preview.svg').write_text(''.join(s))
