from pathlib import Path
import sys
here=Path(__file__).resolve().parent
old=len(sys.argv)>1
if old:sys.path.insert(0,str(here.parent/'insert104'))
from lab97 import *
exec((y/'kits97.py').read_text().split('for n in range(10):')[0])
def targets(a):
 return [int.from_bytes(u.mem_read(a+28+16*j,2),'big')>>8 for j in range(3)]+[ext(a,3)>>8]
if old:
 for mode in range(4):
  for n in range(2):
   loadkit((here/f'round105-{mode}-{n}.bin').read_bytes())
   for t in range(16):
    assert targets(snd(t))[:3]==[0]*3,(mode,t,targets(snd(t)))
 print("HW104 decoder sees NONE in all extended LFO fields PASS")
 sys.exit()
for n in range(10):
 blob=(y.parent/'insert104'/f'kit100-{n}.bin').read_bytes()
 loadkit(blob)
 out=savekit()
 assert out==blob,[(j,x,z) for j,(x,z)in enumerate(zip(blob,out)) if x!=z][:20]
print('HW104 to HW105, 10 kits, 160 sounds byte-identical PASS')
for mode in range(4):
 for n in range(2):
  loadkit(blob)
  target=[]
  for t in range(16):
   a=snd(t)
   call(env['select97'],a,0,mode)
   ids=[101+(16*n+t+7*j)%27 for j in range(4)]
   for j,k in enumerate(ids[:3]):u.mem_write(a+28+16*j,bytes([k,0]))
   call(env['lfo4_on_set'],a,104,ids[3]<<8,0)
   target.append(ids)
  src=state()
  data=savekit()
  (y/f'round105-{mode}-{n}.bin').write_bytes(data)
  for t in range(16):
   for j,k in enumerate(target[t][:3]):
    p=60+t*359+54+2*j
    assert data[p:p+2]==bytes([0,0xc0+k-101]),(t,j,data[p:p+2])
  loadkit(blob);loadkit(data)
  assert [targets(snd(t)) for t in range(16)]==target
  assert data==savekit()
  for t in range(16):
   a=snd(t)
   call(env['select97'],a,0,mode)
   assert targets(a)==target[t]
   call(env['select97'],a,0,(mode+1)%4)
   assert targets(a)==[k if k<109 else 0 for k in target[t]],(t,targets(a),target[t])
print('HW105 8 kits, 128 sounds, 512 DEST fields, round trip all 101..127, reselection and effect reassignment PASS')
