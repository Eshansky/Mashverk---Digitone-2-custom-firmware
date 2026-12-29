import chain145 as a
from bus145 import kernel144
import traceback
for f in [kernel144,a.push,a.pull,a.filt]:
 try:print(f.__name__,len(f()))
 except BaseException:traceback.print_exc(limit=4)
