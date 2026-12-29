from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.argv=['irq','105','105','early']
exec(compile((root/'audio_irq.py').read_text().split('valid=0')[0],'audio_irq.py','exec'))
exec((root.parent/'hw96-verified/base.py').read_text().split('start()\nassert irq')[1].replace("(0)=='idle'","assert irq(0)=='idle'",1))
print('kit',hex(kit))
assert all(0x40000000<sound(i)<0x47000000 for i in range(16))
for i in range(16):
 put(0x800052a8+4*i,sound(i))
 call(env['select97'],sound(i),0,0)
res=[]
for k in [0,16,8,0]:
 for t in range(16):
  call(env['select97'],sound(t),0,int(t<k))
  if t<k:
   for n,raw in enumerate((t*6-40,t%2,127-t*5)):
    call(env['lfo4_on_set'],sound(t),117+n,(raw*256)&0xffffffff,0)
 for j in range(8):
  assert irq(j+3)=='ok'
  raw=bytes(u.mem_read(0x80005e60,2688))
  w=[frame(i,65) for i in range(16)]
  expected_words=[0x8000|((127-t*5)<<8)|((t%2)<<7)|(t*6+23) if t<k else 0 for t in range(16)]
  assert w==expected_words,(k,j,w,expected_words)
  res.append(raw)
 print('active',k,'first',hex(w[0]),'last',hex(w[-1]))
assert not m.fault_report(),m.fault_report()[:4]
(root/'route97.bin').write_bytes(b''.join(res))
print('32 actual IRQs, instant commit, 16 configs and clearing all stale commands PASS')
