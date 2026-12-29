from audit import app
from lab97 import *
assert fw.container.find(3).unpack()==app
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
blob=Path('../builds/HW74/checks/pulse-kit0.bin').read_bytes()
loadkit(blob)
assert savekit()==(X/'control0.bin').read_bytes()
for tag in [0x2000,0x3000,0x3100,0x6000,0x6080,0x4000,0x5000,0x7000]:
 loadkit(blob)
 for t in range(16):
  a=snd(t)
  u.mem_write(a+223,bytes([t]))
  call(env['ext_set'],a,13,tag|(t*7 if tag!=0x2000 else 0))
 original=state()
 payload=savekit()
 loadkit(blob);loadkit(payload)
 print(hex(tag),'filter',list(u.mem_read(snd(t)+223,1)[0] for t in range(16)),'tag retained',sum(a[13]==b[13] for a,b in zip(original,state())),hex(original[1][13]),hex(state()[1][13]))
