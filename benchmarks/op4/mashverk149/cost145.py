import groups145 as q
from groups145 import *
from unicorn import UC_HOOK_CODE
n=0
def ins(*args):
 global n
 n+=1
def measure():
 global n
 h=u.hook_add(UC_HOOK_CODE,ins)
 try:
  n=0;call(env['env_tick']);return n
 finally:u.hook_del(h)
for test in ('off','dry','gate','mod','locks'):
 initial(10,8,test!='dry',[7,56,448,3584])
 if test=='off':cf.arm(0,0)
 if test in ('mod','locks'):
  for t in bus:
   for L,d in enumerate((43,67,90)):u.mem_write(snd(t)+22+16*L,struct.pack('>8H',112<<8,2<<8,64<<8,d<<8,1<<8,0,0,80<<8))
   val(t,104,90);val(t,108,50)
 if test not in ('off','dry'):
  for t in bus:cf.hit(t,locks=[(90,110<<8),(67,33<<8)] if test=='locks' else [])
 print(test,measure(),measure(),measure())
