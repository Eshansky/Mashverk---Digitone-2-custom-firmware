"""Re-run the same native guard harness with the HW90 and HW91 clock locations."""
from pathlib import Path
import sys
rev = sys.argv[1]
assert rev in ('91','92')
source = Path('scripts/poly82.py').read_text()
source = source.replace("from verify87 import SHA",f"from verify{rev} import SHA")
source = source.replace("OP4-HW{rev}-candidate.syx",f"OP4-HW{rev}-candidate.syx")
if rev=='91':
    source=source.replace('../benchmarks/op4/op4-code.bin','../backups/pre-hw92/op4-code.bin')
assert source.count('0xbe7df9')==1
source=source.replace('0xbe7df9','0xbe8336' if rev=='91' else '0xbe8715')
source=source.replace("types=(groups[kind]", "groups['four']=[14,5,11,12]*4\ntypes=(groups[kind]")
sys.argv[1]='87'
exec(source)
