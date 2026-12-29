"""Validate each actual machine-select preset and its reselect behavior."""
from op4_coldfire import *
from unicorn import UC_HOOK_CODE
import drum_layout as dr, op4_layout as op, wave_layout, chip_layout, cz17_layout, west_layout
from init68 import INIT
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
def hook(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 def arg(i):return rd(a+4+4*i)
 if addr==0x40031880:u.mem_write(kit+52+222,bytes([arg(2)]))
 elif addr==0x40037326:
  j=arg(1)
  assert j not in wrote
  wrote[j]=arg(2)
 uc.reg_write(UC_M68K_REG_D0,0x80060000)
for a in (0x40031880,0x40037326,0x4018a97a,0x40041a40):
 u.mem_write(a,b'\x4e\x75')
 u.hook_add(UC_HOOK_CODE,hook,begin=a,end=a)
# The voice setup object is absent in this synthetic UI. Return a null VC_OF.
for a in (0x4003e41a,0x40030af8):u.mem_write(a,b"\x70\x00\x4e\x75")
assert len(INIT)==10
snapshot={}
for t,v in INIT.items():
 if t==6:
  ids=[row[1] for row in op.params]+op.extra_ids
  encode=lambda j,x:op.raw(j,x) if j<40 else x<<8
  slots=op.slot_order
 elif t in dr.types:
  ids=dr.ids
  slots=dr.slots
  encode={13:dr.epraw,14:dr.kickraw}.get(t,dr.raw)
 else:
  mod={7:wave_layout,8:chip_layout,9:cz17_layout,10:west_layout}[t]
  ids=mod.ids[:len(v)];slots=mod.slots[:len(v)]
  encode=mod.raw
 expected={ids[j]:encode(j,x) for j,x in enumerate(v)}
 assert len(expected)==len(v)
 for source in [0,4,5 if t!=5 else 6]:
  print("switch",source,t,flush=True)
  u.mem_write(kit+52+222,bytes([source]));wrote={}
  call(sy['smp_machine_commit'],0,0,t,0,0)
  assert wrote==expected,(source,t,wrote,expected)
  snapshot[t]={slot:op.packed(j,v) if t==6 else wrote[ids[j]] for j,slot in enumerate(slots)}
  wrote.clear()
  call(sy['smp_machine_commit'],0,0,t,0,0)
  assert not wrote,(t,wrote)
 print(t,len(expected),'init, reselect PASS')
assert sum(map(len,INIT.values()))==254
Path('../builds/HW74/checks/initial.json').write_text(json.dumps(snapshot))
print('254 defaults PASS')

