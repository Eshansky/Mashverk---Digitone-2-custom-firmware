from lab97 import *
exec((y.parent/'insert-lab/heap_model.py').read_text().replace('from lab import *',''))
X=y.parent/'insert-lab'
def loadkit(data):
 assert len(data)==10752
 u.mem_write(0x80030000,data);assert call(0x400ddc52,kit,0x80030000)&255
def savekit():
 assert call(0x400dde44,0x80030000,kit,0)&255
 return bytes(u.mem_read(0x80030000,10752))
def snd(t):return kit+52+1163*t
def state():return [row(snd(t)) for t in range(16)]
def pack(a,n):
 call(env['select97'],a,0,1)
 for k,j in enumerate([(n&127)-63,n>>7&1,n>>8&127]):
  call(env['lfo4_on_set'],a,117+k,(j*256)&0xffffffff,0)
 assert ext(a,13)==n
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob)
 old=state()
 assert old==json.loads((X/f'old{n}.json').read_text())
 ref=savekit()
 assert ref==(X/f'control{n}.bin').read_bytes()
 for i in range(16):
  if i!=n:pack(snd(i),0x8000|((16*n+i)%127)|((i%2)<<7)|(((i*31+n*7)%128)<<8))
 expected=state()
 data=savekit()
 assert all((60<=i<5804 and (i-60)%359 in {28,29,354,*[36+8*k+j for k in range(8) for j in [0,1]]})or a==b for i,(a,b) in enumerate(zip(ref,data)))
 (y/f'mixed{n}.bin').write_bytes(data)
 loadkit(blob);assert state()==old
 loadkit(data)
 restored=state()
 assert savekit()==data
 for i,(a,b) in enumerate(zip(expected,restored)):
  assert a[:8]==b[:8] and a[13]==b[13],(i,a,b)
  if i==n:assert a==b
  else:assert b[15]==0 and b[16:]==[0x7f7f]*4
print('10 kits, 160 legacy sounds byte exact. 150 active FX, MOD and mixed kit round-trip PASS')
for i in range(16):put(0x800052a8+4*i,snd(i))
for n in range(16):
 a=snd(n)
 val=0x8000|(n*7<<8)|(n*8)
 pack(a,val)
 u.mem_write(0x80005e60,bytes(2688));call(env['env_tick'])
 assert rd(0x80005e60+298+146*n)>>16==val
print('ColdFire env_tick sends 16 settings immediately PASS')
