"""Continuously feed both packet types between real voice blocks, compare to no transfer."""
from pathlib import Path
loc=Path(__file__).parent
source=(loc/'early132.py').read_text().split('before=run(True)')[0]
source=source.replace('64,0,64,0,0,127,0,0','64,0,32,0,0,127,0,0')
rx=(loc/'overlap132.py').read_text()
inject=rx[rx.index('  serial='):rx.index('  a,c,s=block')].replace('off=360*(serial-1)','off=360*b').replace('if not slot','if slot<64')
exec('def inject(x,b,slot):\n'+inject)
source=source.replace('  meter(x,','  if transfer is not None:inject(x,b,transfer)\n  meter(x,')
source=source.replace(' return output(x)',''' start=x.s.mem.r(e.LAST)
 a=output(x)
 delta=x.s.mem.r(e.LAST)-start
 print('slot',transfer,'ACKs during playback',delta)
 assert delta==(64 if transfer is not None else 0)
 return a''')
exec(source)
transfer=None
ref=run(False)
for transfer in (0,64):
 test=run(True)
 print('maximum pre-AMP error',np.max(abs(ref-test)))
 assert np.array_equal(test,ref)
print('PASS both voices identical during 64 consecutive TWIN or CYCLE packet deliveries.')
