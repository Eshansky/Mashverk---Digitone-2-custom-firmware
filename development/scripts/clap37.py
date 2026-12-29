from ana_test import *
import drum_layout as dr
orig=h.set_mnm
def controls(t,p):
 orig(6,p);h.mem.put(M.FRAME+148,11)
h.set_mnm=controls
w.slots=dr.slots;w.raw=dr.raw
v=dr.defaults[1].copy()
v[1]=1;v[4]=30;v[7]=0;v[9]=100;v[12]=0
x,_=play(mem,v,36)
spacing=48000/(166-119*v[4]/127)
for j in range(3):
 i=round(j*spacing)
 def rms(q):return math.sqrt(sum(v*v for v in x[q:q+60])/60)
 print(i,rms(i),rms(i+200),flush=True)
 assert rms(i)>5*rms(i+200)
print('CLAP bursts OK')
