"""Receive the first eight control words over normal packets. No fake insert states."""
from pathlib import Path
s=Path(__file__).with_name('digikit114.py').read_text()
s=s.replace('  exec(s)\n elif suite', '''  assert s.count("    if not b:")==1
  s=s.replace("    if not b:","    if False:").replace("if case in ('reverse','tape','setFX'):","if b>=9 and case in ('reverse','tape','setFX'):").replace('for b in range(3):','for b in range(11):')
  s=s.replace("state=r\\n  r=state.fresh_call","assert valid, (ver,b,case)\\n  state=r\\n  r=state.fresh_call")
  exec(s)
 elif suite''')
exec(s)
