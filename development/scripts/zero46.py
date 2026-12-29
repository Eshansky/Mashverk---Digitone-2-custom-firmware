from pathlib import Path
src=Path('scripts/ab46.py').read_text()
exec(src.split('for name,m,patch')[0]+src[src.index('import west_test'):src.index('assert osc')])
west.sc.defaults[19]=3
west.sc.defaults[27]=4
west.sc.defaults[22]=11
west.sc.defaults[30]=12
assert osc(a,10)==osc(b,10)
print('ZERO PASS')
