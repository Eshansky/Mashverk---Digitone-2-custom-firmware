"""Measure the same HW87 guard with the moved trailing SHARC clock site."""
import sys
from pathlib import Path
assert sys.argv[1] in ('10-move','10-dense','10-roll','load-move')
sys.argv.insert(1,'87')
src=Path('scripts/poly82.py').read_text().replace('from verify87 import SHA','from verify90 import SHA').replace('OP4-HW{rev}-candidate.syx','OP4-HW90-candidate.syx')
assert src.count('0xbe7df9')==1
exec(src.replace('0xbe7df9','0xbe7ead'))
