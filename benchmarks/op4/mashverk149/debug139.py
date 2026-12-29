from pathlib import Path
s=Path(__file__).with_name('lanes139.py').read_text()
s=s.replace("select=call", """from unicorn import UC_HOOK_CODE
from collections import deque
trace=deque(maxlen=22)
def hook(uu,addr,sz,x):trace.append((hex(addr),hex(uu.reg_read(K.UC_M68K_REG_A7)),uu.mem_read(addr,6).hex()))
u.hook_add(UC_HOOK_CODE,hook)
select=call""")
try:exec(s)
except:
 print(*trace,sep='\n')
 raise
