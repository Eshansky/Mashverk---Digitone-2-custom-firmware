from lab97 import *
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
def choose(i,m):call(env['select97'],snd(i),0,m)
def mode(v):
 k=v[13];return 4 if k==8192 else 1 if k&0x8000 else 2 if k&0xf000==0x4000 else 3 if k&0xf000==0x7000 else 0
def check(modes):
 for i,n in enumerate(modes):
  v=row(snd(i));assert mode(v)==n,(i,v,n)
  x=[k for k in range(109,128) if call(env['id105'],snd(i),k)]
  assert len(x)==[6,2,8,6,0][n],x
blob=Path('../builds/HW74/checks/pulse-kit0.bin').read_bytes()
loadkit(blob)
for j in range(16):choose(j,4)
check([4]*16)
empty=savekit()
loadkit(blob);loadkit(empty);check([4]*16)
print('16 tracks blank save/load, no FX targets PASS')
for j in range(16):
 put(0x800052a8+4*j,snd(j))
 choose(j,1)
u.mem_write(0x80005e60,bytes(2688));call(env['env_tick'])
assert all(rd(0x80005e60+298+146*j)>>16==0xb053 for j in range(16))
for j in range(16):choose(j,4)
u.mem_write(0x80005e60,bytes(2688));call(env['env_tick'])
assert not any(rd(0x80005e60+298+146*j)>>16 for j in range(16))
print('16/16 active SHIFT -> bypass in fresh frame PASS')
for trial in range(5):
 loadkit(empty); plan=[(trial+i)%5 for i in range(16)]
 for i,k in enumerate(plan):choose(i,k)
 check(plan);prev=state();data=savekit()
 loadkit(empty);loadkit(data);print('expected',plan,'got',[mode(v) for v in state()])
 check(plan);assert savekit()==data
print('80 mixed tracks, explicit zero-depth Pulse Gate distinguished from BYPASS PASS')
for j in range(10):
 blob=(y.parent/f'insert105/kit100-{j}.bin').read_bytes()
 loadkit(blob)
 print('Legacy',j,[mode(v) for v in state()])
 assert savekit()==blob
print('160 legacy insert kit tracks saved bit for bit PASS')
