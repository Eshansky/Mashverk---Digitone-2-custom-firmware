from lab97 import *
import fx100
exec((y/'ui.py').read_text().split("for id in [*range")[0])
def pick(m):
 press(right)
 for j in range(6):press(up)
 for j in range(m):press(down)
 show('menufx%d'%m)
 press(yes)
def set100(id,n):
 call(0x40037b74,ps,id,(n*256)&0xffffffff,0,0,1,1)
 assert get(id)&255==n,(id,n,get(id))
for m,(name,params) in enumerate(fx100.fx,2):
 pick(m)
 print(name,ids(),row(snd))
 assert ids()==list(range(353+(m-2)*8,361+(m-2)*8))
 assert [get(i)&255 for i in ids()]==[p[-1]for p in params]
 show('fx%d'%m)
 heldcheck()
 for k in range(8):
  for n in [0,params[k][2],params[k][3]]:
   prev=row(snd);set100(ids()[k],n)
   assert sum(a!=b for a,b in zip(prev,row(snd)))<=1
 for k in range(8):put(call(0x40113346,view+148,k),16)
 show('turn%d'%m)
pick(0)
assert row(snd)==baseline,(row(snd),baseline)
print('Menu, defaults, bounds, locks and audition without losing gate PASS')
