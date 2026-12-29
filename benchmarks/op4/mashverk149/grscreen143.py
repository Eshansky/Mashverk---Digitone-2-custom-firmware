from pathlib import Path
exec(Path(__file__).with_name('uigr143.py').read_text().split('p0=None')[0])
sy=json.loads((y/'cf/hw41/symbols.json').read_text())
exec((y/'sweep137.py').read_text().split('# Test same refresh callback')[1].split('from unicorn')[1].split('for now in (1000')[0].join(('from unicorn','')))
for now in [1000,0xffffffef]:
 dirty.clear();put(stamp,now);put(SH,100)
 put(SH+96,0,0,0,0,0,0,0);pixels(handler())
 assert rd(SH+68)==17 and rd(SH+72)==0
 put(SH,110);put(SH+96,0,0,0,0,0,106,12)
 for k in (1,4,16,47,59):poll(now+k)
 assert not dirty,dirty
 poll(now+60);assert dirty==[(now+60)&0xffffffff],dirty
 pixels(handler());assert rd(SH+72)==12
 dirty.clear()
 put(SH,250);put(SH+120,0)
 for k in (61,90,119):poll(now+k)
 assert not dirty
 for k in range(120,421,60):
  poll(now+k);pixels(handler());print(k,rd(SH+72))
 assert rd(SH+72)==0
 dirty.clear()
 for k in (491,600,715):poll(now+k)
 assert not dirty
print('PASS meter poll, peak, decay, stale telemetry, idle, rollover')
