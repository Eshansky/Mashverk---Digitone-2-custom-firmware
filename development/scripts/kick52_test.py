from ana_test import *
import drum_layout as dr,sys
w.slots=dr.slots[:16];w.raw=dr.kickraw
orig=h.set_mnm
h.set_mnm=lambda t,c:orig(14,c)
def run(v,n=12,trigs=(0,)):
 x,c=play(mem,v,n,trigs=trigs)
 assert all(map(math.isfinite,x)) and max(map(abs,x))<=.941
 print(max(map(abs,x)),x[:4],max(c),flush=True)
 return x
v=dr.defaults[4].copy()
if __name__!='__main__':pass
elif len(sys.argv)>1:
 k=int(sys.argv[1]);v[8]=k
 if k==0:v[14]=64;v[1]=0
 if k==1:v[2]=63;v[14]=78;v[15]=98
 if k==3:v[1]=95;v[3]=56;v[14]=48;v[6]=76
 x=run(v,360)
 Path(f'../builds/HW52/checks/k{k}.pcm').write_bytes(struct.pack('<%df'%len(x),*x))
else:
 x=run(v,24,(0,12));assert any(x) and x[:384]==x[384:]
 for z in [0,127]:
  t=[z]*16;t[8]=z%4;run(t)
 v[7]=v[11]=0;assert not any(run(v))
