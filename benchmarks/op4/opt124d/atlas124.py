from smoke import *
import candidate124 as fw
import atlas_check as atlas
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest())
atlas.old=new;atlas.new=fw
def loadtest(p,m):
 z=Run(fw);audio=capture(z.x);costs=[]
 for j in range(96):
  f=e.make(2,[6]*16)
  for i in range(16):
   f.header(FR.MACHINE,i,6);f.header(FR.NOTE,i,(36+i*2)<<8)
   f.header(FR.LEVEL,i,p.level<<8)
   f.sound(i,p.raw);f.header(FR.FILTER,i,10)
   f.sound(i,{66+u:v<<8 for u,v in enumerate([40,58,88,96,0,0,36,90,42,1])})
   vals=[12+(j//8)%6,114,22,119,0,36,0,109] if m==7 else standard(6)
   word=(0x6080 if m==7 else 0x6000)|((j%8)<<9)|vals[(j+7)%8]
   f.put(298+146*i,word)
   if j in (1,48,49,81):f.trigger(i,masks=(34,38,40))
   if j in (42,73):f.trigger(i,masks=(36,))
  cost=z.go(setup(f,j).to_bytes())
  assert np.isfinite(audio.pop()).all()
  assert sum(pc==0xbe8554 for pc,t in trace())==16 and not z.r(G.BLOWN_COUNT) and not z.r(G.SKIPS)
  if j in [15,72]:
   assert all(z.r(l.STATE+4*(7+32*i))==10 for i in range(16))
   assert all(z.r(0x200de008+i*256)==1 for i in range(16))
  costs.append(cost*100/P)
 print(p.name,'insert',m,'peak %.3f mean %.3f block %d'%(max(costs),np.mean(costs[24:]),np.argmax(costs)),flush=True)
 return max(costs)
patches=[p for p in atlas.presets.values() if p.ty==6]
assert len(patches)==12
if 'stress' in sys.argv:
 peaks=[loadtest(p,m) for p in patches for m in (7,6)]
 print('ATLAS 24 runs 16 lanes worst',max(peaks),'PASS')
else:
 for p in patches:atlas.trial(p)
 print('ATLAS 12/12 exact PASS')
