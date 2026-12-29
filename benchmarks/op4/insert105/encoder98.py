from lab97 import *
exec((y/'ui.py').read_text().split('for id in [*range')[0])
def config():
 print('values',ids(),[get(r)&255 if r else '-' for r in ids()])
config()
print('view',hex(rd(view+108)),hex(rd(view+104)))
press(right);press(yes);config()
put(0x405cd2a4,0x80071000,0x80071000,0x80071400);constant(0x400379dc,0);constant(0x4003f1ae,0);put(view+108,0x80090000);put(0x42c5a9a0,0x44080000);constant(0x4004f896,64);constant(0x40047386,1);put(0x80091108,1);put(0x80091118,1);constant(0x400496d2,0);turn(1,1)
config()
def val(id):
 q=get(id)&255
 return q-256 if q>127 else q
def test(enc,delta):
 active=ids()
 rid=active[enc-1]
 prev={j:val(j) for j in active if j}
 for n in range(36):
  turn(enc,delta)
  if rid and val(rid)!=prev[rid]:break
 after={j:val(j) for j in active if j}
 changed=[j for j in prev if prev[j]!=after[j]]
 print('Knob',enc,'ID',rid,'delta',delta,'reports',n+1,'changed',changed,prev.get(rid),'->',after.get(rid))
 assert changed==([rid] if rid else []),(active,prev,after)
 if rid:assert (prev[rid]<after[rid])==(delta>0)
for i in [1,2,4,3,5,6,7,8]:test(i,1)
show('shiftturn')
for i in [1,2,4]:test(i,-1)
call(0x40037b74,ps,350,0,0,0,1,1)
test(1,-1)
assert val(350)<0
show('shiftdown')
press(left);press(yes)
for i in [1,2,3,4,5,8]:test(i,-1 if i==5 else 1)
show('pgturn')
press(yes)
test(5,1);test(8,-1)
show('editturn');press(no)
print('FX encoder event path, empty positions, signed zero crossing and A/B/C/D/E/H edit controls PASS')

press(right)
for k in range(4): press(up)
press(down);press(down);press(yes)
assert ids()==list(range(353,361))
assert val(359)==64
test(7,1)
test(7,-1)
for k in range(128):
 call(0x40037b74,ps,359,k*256,0,0,1,1)
 assert val(359)==k
print("Tape G encoder, default 64 and 128 stored values PASS")
