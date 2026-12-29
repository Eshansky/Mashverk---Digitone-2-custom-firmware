from pathlib import Path
exec(Path(__file__).with_name('release141.py').read_text().split('assert (root/\'cap141.log\')')[0])
for k,marks in checks.items():
 f=root/(k+'.log')
 if not f.exists():print('not run',k);continue
 s=f.read_text()
 if f.stat().st_mtime<syx.stat().st_mtime:print('stale',k)
 if 'Traceback' in s or 'AssertionError' in s:print('failed',k)
 for marker in marks:
  if marker not in s:print('missing',k,marker[:24])
