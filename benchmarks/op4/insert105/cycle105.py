from live105 import *

for k in (0x42430000,0x44640000,0x44500000,0x40290000):
 u.mem_write(k,(y/('fresh/%08x.bin'%k)).read_bytes())
u.mem_write(0x401aede8,bytes.fromhex('203c800aaaa04e75'))
call(0x400dc4d0)
initialize()
half(0x80005e60+34,65535)
for i in range(16):
 val(i,101,0)
 val(i,104,8)
 val(i,108,80)
 lfo(i,0,[127,108,16,16][i%4],64)
 lfo(i,1,24 if i%4==3 else 105,64)
 lfo(i,2,103,64)
transmit()
half(0x80005e60+34,0)
base=[r16(addr(t,8)) for t in range(16)]
result=[]
def check(uc,pc,size,d):result.extend(r16(addr(t,8)) for t in range(16))
u.hook_add(UC_HOOK_CODE,check,begin=0x40137726,end=0x40137726)
evaluate()
print('LFO1 depth before, during, after',base,result,[r16(addr(t,8)) for t in range(16)])
assert len(result)==16 and all((b>a if t%4==0 else b==a) for t,(b,a) in enumerate(zip(result,base)))
assert [r16(addr(t,8)) for t in range(16)]==base
print('Mod Env to LFO normally allowed, disabled on direct and indirect return paths, work cells restored PASS')
