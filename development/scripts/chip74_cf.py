"""Count executed ColdFire instructions over a whole 16-step cycle at 120 BPM."""
from op4_coldfire import *
from unicorn import UC_HOOK_CODE
import statistics,hashlib
file=Path('../builds/HW74/DN2-HW74-OS1.11.syx')
assert file.read_bytes()==Path('../builds/OP4-HW74-candidate.syx').read_bytes()
print(hashlib.sha256(file.read_bytes()).hexdigest())
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
keys=[kit+52+1163*t for t in range(16)]
for i,key in enumerate(keys):
 put(0x800052a8+i*4,key)
 u.mem_write(key+222,b'\x08')
weight=rd(sy['gr_weight']+8*4)
print('CHIP',weight,'x16 guard',call(sy['gr_kit_total']),'last accepted',call(sy['gr_allowed'],15,8))
assert call(sy['gr_kit_total'])==16*weight==163072
addr=0x80005e60
def half(address,v):u.mem_write(address,struct.pack('>H',v))
half(addr+216,120*120)
# Count the extension's own pre-LFO wrapper only. The stock LFO pass is common.
u.mem_write(0x40137726,bytes.fromhex('4e75'))
counter=0
def count(uc,a,n,_):
 global counter
 counter+=1
u.hook_add(UC_HOOK_CODE,count,begin=0x46800000,end=0x46807000)
def tick():
 global counter
 counter=0
 call(env['env_tick'])
 return counter
def pre():
 global counter
 counter=0
 call(env['env_pre'],0x80060000,0x10000,65535,65535,0x80030000,0x80030100,0)
 return counter
def mode(rows,gates,length,equal=False):
 for key in keys:call(env['ext_drop'],key)
 tick()
 for i,key in enumerate(keys[:rows]):
  # Same timing, different first steps. Disabled steps keep their level.
  for k,v in [(8,5<<8),(9,length<<8),(10,22<<8),(11,45<<8),(12,64<<8),(14,256),(15,32512 if i<gates else 0),(16,0x7f68 if equal else 0x7f60|8|(i%8)),(17,0xf789),(18,0x0ae7),(19,0xf0af)]:
   call(env['ext_set'],key,k,v)
 half(addr+34,65535)
 onset=tick()
 half(addr+34,0)
 prior=pre()
 seq=[onset]+[tick() for _ in range(2999)]
 assert pre()==prior
 row=dict(records=rows,active=gates,length=length,unison=equal,pre=prior,first=onset,mean=round(statistics.mean(seq),2),peak=max(seq),low=min(seq),guard=call(sy['gr_kit_total']))
 assert row['guard']==163072
 print(row,flush=True)
 return row
empty=mode(0,0,16)
baseline=mode(16,0,16)
for n,length,ident in [(1,16,False),(8,16,False),(16,16,False),(16,1,False),(16,16,True)]:
 result=mode(16,n,length,ident)
 delta=result['mean']-baseline['mean']
 print('gate only, delta per tick',round(delta,2),'extra M instr/s',round(delta*.0015,4),'share of 132 M instr/s model',round(delta/880,4),'%',flush=True)
print('without extended rows -> 1 active')
mode(1,1,16)
print('CHIP CF comparison PASS')
