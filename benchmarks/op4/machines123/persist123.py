from live105 import *
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
params=[1+8*j+3 for j in range(3)]+[66,67,68,69,71,72,73,74]
def get(t):
 s=snd(t)
 return (u.mem_read(s+223,1)[0],[r16(s+20+2*i) for i in params],row(s)[13],[(row(s)[j]&127) for j in [8,9,10,11,12,14,15]])
for n in range(6):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob)
 for t in range(16):
  s=snd(t);mode=6+(t+n)%2
  u.mem_write(s+222,bytes([6,8+(t+n)%3]))
  call(env['select97'],s,0,mode)
  for i,x in zip(params,[120,127,66]+[(i*37+n*19+t*7)%128 for i in params[3:]]):half(s+20+2*i,x<<8)
  for j in range(8):val(t,120+j,(j+33*n+t*9)%128 if not(j==4 and mode==7) else t%2)
 before=[get(t)for t in range(16)]
 packed=savekit();loadkit(blob);loadkit(packed)
 for t in range(16):assert before[t]==get(t),(n,t,before[t],get(t))
 assert savekit()==packed
print('96 mixed tracks with new FLTR and FX, all eight filter and insert values, 3 mod destinations and resave PASS')
