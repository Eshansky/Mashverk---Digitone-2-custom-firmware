"""All ATLAS OP-4 sound settings. Four simultaneous notes, releases and retriggers."""
from fixture import *
import candidate122 as new
import sys,csv
sys.path.append('../music/Atlas')
from palette import P as presets
from dnfw.waverider import dsp as D
def trial(p):
 a,b=Run(old),Run(new);ca=capture(a.x);cb=capture(b.x)
 times=[];h=hashlib.sha256();peak=0
 for j in range(224):
  f=e.make(2,[6]*4)
  for i in range(4):
   f.header(FR.MACHINE,i,6);f.header(FR.NOTE,i,([36,48,55,65][i]+(j//96)*2)<<8)
   f.header(FR.LEVEL,i,p.level<<8);f.header(FR.FILTER,i,p.flt)
   f.sound(i,p.raw)
   if j in (1,96,97,192):f.trigger(i,masks=(34,38,40))
   if j in (81,144):f.trigger(i,masks=(36,))
  pkt=setup(f,j).to_bytes()
  a.go(pkt);ma=measure(a)
  b.go(pkt);mb=measure(b)
  assert len(ma)==len(mb)==4
  main,tr=verify(a.x,b.x,ca,cb)
  start=D.MNM_RENDER_DM+512
  assert all(a.r(pos)==b.r(pos) for pos in range(start,start+224*4,4))
  peak=max(peak,float(abs(main).max()))
  h.update(main.tobytes());times.append([np.mean(ma),np.mean(mb)])
 x,y=np.mean(times[8:],axis=0)
 assert peak>0
 row=[p.name,len(times),round(x),round(y),round(100*(x-y)/x,3),round(peak,6),h.hexdigest()]
 print(*row[:-1],flush=True)
 return row
if __name__=='__main__':
 pp=[p for p in presets.values() if p.ty==6]
 assert len(pp)==12
 with (here/'atlas.csv').open('w') as file:
  w=csv.writer(file);w.writerow('sound blocks HW121 HW122 saved_pct peak stereo_sha256'.split())
  for p in pp:w.writerow(trial(p))
 print('ATLAS bit exact 12/12')
