"""Save a snapshot in the middle of loading a kit, RAM starts with seed 9501."""
from pathlib import Path
from emu import snapshot
import sys
sys.argv[1:]=['113a','9501','450000000']
exec(compile(Path(__file__).with_name('cold.py').read_text(),'cold.py','exec'))
print('snapshot',snapshot.save(m,str(out/'early.snap')))
