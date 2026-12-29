"""Mixed full stereo pair. Real bass patch on voice 9, unrelated modulated presets on the other nine OP-4 voices."""
import json
from compare import *
import candidate122 as new
def trio(j):
 types=[6]*10+[16,17]*3
 f=e.make(2,[6]*10+[14]*6)
 for i,t in enumerate(types):
  f.header(FR.MACHINE,i,t);f.header(FR.NOTE,i,(36 if i==8 else 43+3*i)<<8)
  f.header(FR.LEVEL,i,68<<8);f.header(FR.FILTER,i,0)
  if i==8:f.sound(i,{k:real['v'][k] for k in range(25,100) if k not in (93,94)})
  elif t==6:
   for k,v in series(['serial','wave','fm','all','cenv','random','mute','sweep','bass','stress'][i],j,i).items():f.param(i,k,v)
  else:
   v=init[t-16][:]
   if t==16:v[4:8]=[14,50,87,115]
   else:v[3]=0;v[7:]=[127]*9
   for a,y in zip(e.dr.slots[:16],v):f.param(i,a,y*256)
  if j%128==1 or (j+i*12)%101==5:f.trigger(i,masks=(34,38,40))
  elif j%128==93:f.trigger(i,masks=(36,))
  f.put(298+146*i,0x5000|((j%8)<<9)|default[(j+7)%8])
 return setup(f,j).to_bytes()
def play():
 a,b=Run(old),Run(new);ca=capture(a.x);cb=capture(b.x)
 main=hashlib.sha256();times=[];active=set()
 for j in range(1024):
  packet=trio(j)
  times.append([a.go(packet),b.go(packet)])
  out,tracks=verify(a.x,b.x,ca,cb)
  active.update(np.nonzero(np.any(tracks,axis=1))[0].tolist())
  main.update(out.tobytes())
  for z in (a,b):assert not z.r(G.SKIPS) and not z.r(G.BLOWN_COUNT)
  if j>=16:assert sum((b.r(0x200de000+256*i)&0xf000)==0x5000 and b.r(0x200de008+256*i)==1 for i in range(16))==16
 assert len(active)==16
 times=np.array(times)
 np.savetxt(here/'combo.csv',times,fmt='%d',delimiter=',',header='HW121,HW122')
 print('10 OP4, 3 VECTOR, 3 SPECTRAL, 16 Disperser',len(times),'bit exact stereo',main.hexdigest())
 print('means',times[32:].mean(axis=0)*100/P,'peaks',times.max(axis=0)*100/P)
if __name__=='__main__':
 real=json.loads(Path('../music/H01-Session/kit.json').read_text())['9']
 assert real['ty']==6
 play()
