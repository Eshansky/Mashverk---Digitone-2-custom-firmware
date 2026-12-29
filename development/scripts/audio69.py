"""Compare stock AMP behavior with a gate-closed and a gate-open voice."""
from pathlib import Path
src=Path('scripts/hw50_timed.py').read_text()
src=src.replace('  r=m4.unpack_call', '''  for t in range(16):f.header(0xa5a,t,t)
  for t in (0,1):
   f.header(FR.NOTE,t,60<<8)
   f.param(t,90,(0 if t==1 else 110)<<8)
  r=m4.unpack_call''')
src=src.replace("  row=dict(n=", """  tap['post']=peaks;tap['stereo']=[max(map(abs,m2.floats(r.state,0x259f68+t*256,64))) for t in slots]
  row=dict(n=""")
src=src.replace('run(int(sys.argv[4])','rows=run(int(sys.argv[4])')
exec(src)
assert all(math.isfinite(z) for x in rows for z in x['stereo'])
assert all(x['post'][0]>0 and x['post'][1]==0 for x in rows[2:])
assert any(x['stereo'][0]>.0001 for x in rows[2:])
assert all(x['stereo'][1]<.000001 for x in rows[2:])
print('Gate closed on SHARC stereo bus PASS')
