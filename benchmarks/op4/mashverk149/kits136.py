from live105 import *
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
print((y/'stage/SHA256SUMS').read_text())
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob)
 assert savekit()==(X/f'control{n}.bin').read_bytes()
 for i in range(16):
  a=snd(i);call(env['select97'],a,0,(i+n)%8)
  u.mem_write(a+222,bytes([19 if i==0 else 18]))
  for z in range(3):
   u.mem_write(a+28+16*z,bytes([[0,67,101,108,109,117,120,127][(i+n+z)%8],0]))
  val(i,107,i+1);val(i,104,90);val(i,108,18)
  assert call(env['lfo4_on_get'],a,107)&65535==(i+1)<<8
 def state136():
  return [(ext(snd(i),6),ext(snd(i),3),ext(snd(i),7),ext(snd(i),13),[r16(snd(i)+28+16*j) for j in range(3)]) for i in range(16)]
 old=state136();data=savekit()
 loadkit(blob);loadkit(data)
 now=state136()
 for i in range(16):assert old[i]==now[i],(i,n,old[i],now[i])
 assert data[60+244]==19
 migrated=savekit()
 assert migrated==data[:178]+bytes.fromhex("39474000")+data[182:]
 loadkit(migrated);assert savekit()==migrated
 for i in range(16):val(i,107,0)
 data=savekit();loadkit(data)
 assert all(ext(snd(i),6)==0x2300 for i in range(16))
print('PASS 10 legacy kits byte exact, BUS migration isolated and idempotent, 160 follower and BUS sounds, LFO route tags, toggling ENV')
