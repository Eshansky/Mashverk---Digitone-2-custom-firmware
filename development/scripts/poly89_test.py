"""Re-use HW87 budget probes unchanged. Exercise new datagrams at driver boundary."""
import sys
from pathlib import Path
assert sys.argv[1] in ('7-move','8-combo')
sys.argv.insert(1,'87')
src=Path('scripts/poly82.py').read_text().replace('from verify87 import SHA','from verify89 import SHA').replace('OP4-HW{rev}-candidate.syx','OP4-HW89-candidate.syx')
src=src.replace('  f.put(2570,tx)',"""  if variant=='combo':
   # 1/128 at 360 BPM. A full stereo loop followed by a DROP.
   tx=(0x61fa,0x810b,0x7d00 if b<14 else 0x7f00,0x810b)[b%4]
  f.put(2570,tx)""")
src=src.replace("if variant in ('live','combo'):assert", "if variant=='live':assert")
src=src.replace("  tap['speed']=w(z.SPEED)","""  tap['speed']=w(z.SPEED)
  if variant=='combo':
   import degrader89 as dg
   tap['gesture']=[w(x) for x in [dg.ARM,dg.CUT,dg.HEAD,dg.WET,dg.REQUEST]]
   # Stock double buffering reads the previous control frame at 0x1c2e81.
   if b<3:assert not w(dg.ARM)
   else:assert w(dg.REQUEST)==1000 and w(dg.ARM)
   if b>=12:assert w(dg.WET)==0x3f800000 and post!=before
   # 64-sample fade begins at block 15. Both channels reach zero at
   # the final sample of block 16, block 17 is the first fully muted one.
   if b==16:assert w(dg.CUT) and dac[31]==dac[63]==0 and tap['peak_out']>0
   if b>=17:assert w(dg.CUT) and tap['peak_out']==0""")
exec(src)
