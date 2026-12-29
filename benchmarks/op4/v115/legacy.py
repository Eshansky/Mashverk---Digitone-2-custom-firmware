from lab97 import *
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
blob=Path('../builds/HW74/checks/pulse-kit0.bin').read_bytes()
loadkit(blob)
for t in range(16):
 call(env['select97'],snd(t),0,4)
 for j in range(3):u.mem_write(snd(t)+28+j*16,bytes(2))
empty=bytearray(savekit())
for t in range(16):
 pos=60+359*t
 for j in range(8):empty[pos+36+8*j:pos+38+8*j]=bytes(2)
 if t<8:empty[pos+55+(t%3)*2]=0xc0+109-101+t
loadkit(bytes(empty))
print('Legacy with only LFO routing', [v[13] for v in state()])
assert [v[13] for v in state()]==[0]*8+[8192]*8
explicit=savekit();loadkit(blob);loadkit(explicit)
assert [v[13] for v in state()]==[0]*8+[8192]*8
for t in range(8):call(env['select97'],snd(t),0,4)
saved=savekit();loadkit(blob);loadkit(saved)
assert [v[13] for v in state()]==[8192]*16
print('HW108 dry Pulse Gate with only LFO target remains active. 8 blank slots default to BYPASS. Explicit bypass survives reloading PASS')
