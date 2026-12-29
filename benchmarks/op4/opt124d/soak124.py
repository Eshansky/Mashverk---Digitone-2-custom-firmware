from smoke import *
import atlas_check as at,candidate124 as fw
print(hashlib.sha256(fw.syx.read_bytes()).hexdigest())
def soak(n):
 sounds=[p for p in at.presets.values() if p.ty==6]
 sounds.extend([sounds[q]for q in (6,7,9,11)])
 z=Run(fw);meter=capture(z.x)
 hist=[];loc=0;wraps=0;prior=0;hi=0;audio=0.
 for j in range(3200):
  f=e.make(2,[6]*n)
  for t,p in enumerate(sounds[:n]):
   f.header(FR.MACHINE,t,6);f.header(FR.LEVEL,t,p.level<<8);f.header(FR.NOTE,t,(36+t*2)<<8)
   f.sound(t,p.raw);f.header(FR.FILTER,t,10)
   f.sound(t,{66+i:u<<8 for i,u in enumerate([64,46+((j//6+t)%57),81,87,0,0,36,90,42,1])})
   # Offset different taps by one step. Update all eight control words
   # every eight blocks, all voices in sync. Exercise real recirculation.
   v=[12+((j//8)%18)+(t%3),111,30,110,0,47,54,101]
   word=0x6080|((j%8)<<9)|v[(j+7)%8]
   f.put(298+t*146,word)
   if j%256 in (1,122,129):f.trigger(t,masks=(34,38,40))
   if j%256 in (99,215):f.trigger(t,masks=(36,))
  cost=z.go(setup(f,j).to_bytes())
  a=meter.pop();assert np.isfinite(a).all();audio=max(audio,abs(a).max())
  assert sum(pc==0xbe8554 for pc,u in trace())==n and not z.r(G.SKIPS) and not z.r(G.BLOWN_COUNT)
  cursor=z.r(0x200de058)
  if cursor<prior:wraps+=1
  prior=cursor
  hist.append(cost*100/P)
  if j%640==639:print(n,j+1,'avg %.3f peak %.3f p99 %.3f block %d'%(np.mean(hist),max(hist),np.percentile(hist,99),np.argmax(hist)),flush=True)
 assert wraps==1 and audio>0.
 print('rendered',n,'every block, zero skips and overruns. ring crossed',wraps,'time. PASS')
soak(16)
