from op4_coldfire import *
import json
from hw21_weights import weights
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
table=[rd(sy['gr_weight']+i*4) for i in range(15)]
print(table)
assert all(table[k]==v for k,v in weights.items())
for n in (8,12,13,14):
 for i in range(16):u.mem_write(kit+52+1163*i+222,bytes([7 if i<n else 4]))
 total=call(sy['gr_kit_total'])
 print(n,total)
 assert total==table[7]*n
 assert call(sy['gr_allowed'],14,7)==int((n+1)*table[7]<=320000)
assert call(sy['gr_visible'])==1
assert call(sy['gr_allowed'],0,8)==1
for t in range(5,15):
 for i in range(16):u.mem_write(kit+52+1163*i+222,bytes([t]))
 assert call(sy['gr_kit_total'])==16*table[t]
print('all ten costs OK')
