from pathlib import Path
exec(Path('scripts/amt58_cf.py').read_text().split('for wave in range')[0])
base=0x80005e60
# Check the actual LFO path. Wave A is independent of each LFO's fractional output.
for k in range(3):
 u.mem_write(0x4463ed18,bytes(0x1800))
 u.mem_write(snd+20,bytes(202))
 u.mem_write(snd+80,bytes([64,3]))
 u.mem_write(snd+22+16*k,struct.pack('>8H',0x7000,0x100,0x4000,30<<8,0x100,0,0,0x5000))
 y=set();low=set()
 for depth in range(0x4101,0x5101,0x137):
  u.mem_write(snd+36+16*k,struct.pack(">H",depth))
  got=frame()[10:12]
  a,b=u.mem_read(mirror+94,2)
  assert got==bytes([a,3]),(k,got,a,b)
  y.add(a);low.add(b)
 print('LFO',k+1,len(y),len(low),flush=True)
 assert len(y)>1 and len(low)>1
# Test every low byte with distinct voice sounds, non-OP4 controls and null pointers.
for mask in [0xffff,0xaaaa,0x5555]:
 for i in range(16):
  a=kit+52+1163*i
  put(0x800052a8+4*i,a if mask>>i&1 or i%3 else 0)
  u.mem_write(a+222,bytes([6 if mask>>i&1 else 7]))
 for n in range(256):
  buf=bytearray(bytes([n%128,n])*1344)
  buf[34:38]=bytes(4)
  u.mem_write(base,bytes(buf))
  for i in range(16):
   if mask>>i&1:
    for j,key in enumerate(extra_slots):
     v=(n+i+j)%(10 if j<4 else 128)
     u.mem_write(kit+52+1163*i+21+2*key,bytes([v]))
     buf[169+146*i+2*key]=v
  call(env['env_tick'])
  assert bytes(u.mem_read(base,2688))==buf,(mask,n)
 print(hex(mask),'OK',flush=True)
print('16 voices 8 slots PASS')
