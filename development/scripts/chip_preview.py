"""Preview actual ColdFire pixel & label calls with a stand-in font and header."""
import json,sys
arp="--arp" in sys.argv
from pathlib import Path
src=Path('../benchmarks/op4/hw41')
screens=json.loads((src/('arp.json' if arp else 'chip.json')).read_text())
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="660" viewBox="0 0 1000 660"><rect width="100%" height="100%" fill="#11171d"/><g fill="#e1faf9" font-family="monospace"><text x="40" y="46" font-size="25">CHIP   /   HW41</text><text x="960" y="46" text-anchor="end" font-size="16">Эскиз экранов · шрифт и шапка условные</text>']
for n,i in enumerate([0,1,2,3]):
 r=screens[i];x=40+n%2*479;y=78+n//2*290
 page=['PULSE','WAVE','ARP','MACRO'][r['page']]
 title=('ARP   /   '+['UP','DOWN','PING','RAND'][i]) if arp else str(i+1)+'   /   '+page
 s.append(f'<g transform="translate({x} {y})"><text x="0" y="22" font-size="17">{title}</text><g transform="translate(0 42) scale(3.35)" fill="#b2f6f2"><rect width="128" height="64" rx="3" fill="#192b34"/><rect x="2" y="1" width="124" height="8" fill="#95dddc"/><text x="5" y="7" font-size="6" fill="#15242a">CHIP {page}</text><rect x="2" y="12" width="13" height="22" stroke="#b2f6f2" stroke-width="0.7" fill="none"/><rect x="6" y="39" width="5" height="16" stroke="#b2f6f2" stroke-width="0.7" fill="none"/><rect x="7" y="44" width="3" height="10"/><text x="2" y="62" font-size="5">LEV</text><text x="4" y="19" font-size="5">SYN</text><text x="5" y="30" font-size="9">{r["page"]+1}</text>')
 s.append('<path d="'+''.join(f'M{x} {63-y}h1v1h-1Z' for x,y in r['pixels'])+'"/>')
 for xx,yy,t in r['labels']:
  s.append(f'<text x="{xx+.5}" y="{63-yy}" font-weight="bold" font-size="7.5" text-anchor="middle">{t}</text>')
 s.append('</g></g>')
s.append('</g></svg>')
(Path('../builds/HW41')/('ARP-preview.svg' if arp else 'CHIP-preview.svg')).write_text(''.join(s))
