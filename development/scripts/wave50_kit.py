from op4_coldfire import *
import json
assert Path('../builds/OP4-HW50-candidate.syx').read_bytes()==Path('../builds/HW50/DN2-HW50-OS1.11.syx').read_bytes()
sym=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
for n in range(16):
 for i in range(16):u.mem_write(kit+52+1163*i+222,bytes([7 if i<n else 0]))
 curr=call(sym['gr_kit_total'])
 ok=call(sym['gr_allowed'],n,7)
 assert curr==29248*n and ok==(n<10)
 print(n+1,curr+29248,'yes' if ok else 'no')
