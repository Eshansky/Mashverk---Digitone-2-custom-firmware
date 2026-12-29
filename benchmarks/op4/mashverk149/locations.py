from kernel import *
import inspect,engine as e
print(loc.fx.__file__,loc.df.__file__)
print(inspect.getsource(loc.fx.extra)[-2050:])
print(inspect.getsource(loc.df.kernel)[-1380:])
print('SW',hex(sw(0x200a0000)),hex(loc.df.SAVE))
from dnfw.perc import live
print(hex(live.layout(sin=ft.SINE).C['buf']))
