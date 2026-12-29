"""Use firmware GET_VALUE for real page dispatch. Provide the idle UI objects and their vtable getters."""
from pathlib import Path
code=Path(__file__).with_name('encoder111.py').read_text()
a=code.index("u.mem_write(0x4006538e,bytes")
b=code.index('lock=None;calls=0',a)
exec(code[:a]+code[b:code.index('for x in [0,1,60')])
print('Candidate',hashlib.sha256(file.read_bytes()).hexdigest())
from dnfw.patch.assemble import assemble
# Idle host with the panel object reading the selected track via ParameterSet.
vtable=0x80074000;owner=0x80010000;select=owner+324440
put(view,vtable);put(view+104,owner);put(select,vtable+512)
put(vtable+512+104,vtable+1200);u.mem_write(vtable+1200,bytes.fromhex('70004e75'))
put(vtable+84,vtable+1024)
u.mem_write(vtable+1024,assemble('    move.l #0x80040000,%d0\n    move.l %d0,%sp@(4)\n    jmp 0x4003713c\n',base=vtable+1024))
u.mem_write(0x40055bba,bytes.fromhex('70004e75'))
for k in (1,5):
 for left,right in [(1,64),(64,1)]:
  for back in (False,True):
   word=(64-left if back else 63+left)<<8
   writeval(k,word)
   assert call(0x4006538e,view,oid[k],0x80063710)==word
   for j in range(66):
    n=min(64,2+j) if left==1 else max(1,63-j)
    got=turn111(0,k,1 if left==1 else -1)
    assert got==(64-n if back else 63+n)<<8,(k,left,back,j,got)
   assert turn111(0,k+1,-1)==(right+63)<<8
   assert turn111(0,k+1,1)==(64-right)<<8
print('Real GET_VALUE, knob-step call, parameter getter/setter. 8 sweeps end to end. Stops and absolute direction switches PASS')
for t in range(16):
 current=kit+52+t*1163
 u.mem_write(0x42431a6c,bytes([t]));u.mem_write(current+222,b'\x0f')
 u.ctl_remove_cache(ps+1024,ps+1032);u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',current)+b'\x4e\x75')
 for k in (1,5):
  addr=current+20+2*slots[k]
  u.mem_write(addr,struct.pack('>H',64<<8))
  assert delta(0,k,1)==256,(t,k)
  assert delta(0,k+1,1)==-256
print('All track contexts read the correct kit voice PASS')
