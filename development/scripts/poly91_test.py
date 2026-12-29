"""Re-run the same native guard harness with the HW90 and HW91 clock locations."""
from pathlib import Path
import sys
rev = sys.argv[1]
assert rev in ('90','91')
source = Path('scripts/poly82.py').read_text()
source = source.replace("from verify87 import SHA",f"from verify{rev} import SHA")
source = source.replace("OP4-HW{rev}-candidate.syx",f"OP4-HW{rev}-candidate.syx")
if rev=='90':
    source=source.replace('../benchmarks/op4/op4-code.bin','../backups/pre-hw91/op4-code.bin')
assert source.count('0xbe7df9')==1
source=source.replace('0xbe7df9','0xbe7ead' if rev=='90' else '0xbe8336')
source=source.replace("types=(groups[kind]", "groups['four']=[6,7,9,13]*4\ntypes=(groups[kind]")
sys.argv[1]='87'
exec(source)
