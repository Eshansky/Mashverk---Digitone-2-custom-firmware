"""Simulate direct DSP frames; the ColdFire selection limit is unchanged."""
from pathlib import Path
src=Path('scripts/hw50_timed.py').read_text()
assert "notes[t%8]<<8" in src
src=src.replace("notes[t%8]<<8","(40+3*t+(b%2)*2 if mode=='chord' else 40+3*t)<<8")
src=src.replace('  start=b in (','  start=(b in (0,3) if mode!="chord" else True) # ')
src=src.replace('    if ty==7 and mode in', '''    if ty==7 and mode=="base":patch[0]=(90+3*b)%128
    if ty==7 and mode in''')
src=src.replace('  active=0 if switch and b<2 else n','  active=min(n,4*(b+1)) if mode=="stage" else n').replace('  start=(b in (0,3) if mode!="chord" else True) # ','  start=(b==0 if mode=="stage" else b in (0,3) if mode!="chord" else True) # ').replace('   if start and t:f.trigger(t)','   if (start and t) or (mode=="stage" and t>=4*b):f.trigger(t)')
exec(src)
