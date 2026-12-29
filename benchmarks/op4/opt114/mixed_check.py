"""Localize first-frame invalid floats in the stock-based Python snapshot, same A/B driver."""
from pathlib import Path
import sys
source=Path(__file__).with_name('digikit114.py').read_text()
source=source.replace('  assert not cut','''  assert not cut
  for j,addr in enumerate(buf(r,0x254a60,16)+[0x268438,0x2684b8]):
   vals32=np.array(buf(r,addr,32),dtype='<u4')
   missing=np.where(~np.isfinite(vals32.view('<f4')))[0]
   if len(missing):print("nonfinite",ver,b,j+1,hex(addr),len(missing),[hex(v) for v in vals32[missing[:4]]],flush=True)
''')
# Isolate stock FX, no CPU patch. Use only the same three measured blocks.
exec(source)
