from kernel import *
import inspect,sys
from pathlib import Path
import engine as e,disp116 as dp
import opt101, opt102, tape104
print(opt101.__file__,opt102.__file__, tape104.__file__,hex(dp.FX),hex(loc.fx.STATE))
print(inspect.getsource(opt102.shift)[:650])
print(inspect.getsource(tape104.emit)[:900])
print(inspect.getsource(loc.fx.extra)[-410:])
print('end',hex(loc.df.SAVE+52),bs.read_span((p.parent/'wt143f/final7.bin').read_bytes(),D.l2_sw_to_load(0xbed4d3),6).hex())
