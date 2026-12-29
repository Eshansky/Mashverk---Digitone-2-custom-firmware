from bench135 import *
for name,params in [('blend',[64,64,64,127,64,65,64,0]),('reverse',[64.07,63,93,64,63.97,62,64,127]),('edge',[64,63,64,127,64,62,64,127])]:
 x=setup135()
 x.mem.w(0x200bc004,2)
 for j in range(2):
  N=64 if name=='edge' else 4096
  x.mem.w(0x200bc100+4*j,N)
  for i in range(N):x.mem.w(0x86000000+j*1048576+i*4,int(np.float32(.55*np.sin(i*.05*(1+j))).view('u4')))
 costs=[];ps=[];skip=0;peak=0
 for b in range(83):
  f=e.frame(b,n=4,note=60,trig=False)
  for j in range(4):
   f.header(FR.MACHINE,j,15)
   for idx,val in zip([32,35,36,38,40,41,42,43],params):f.param(j,idx,round(val*256))
   if b%7==1:f.trigger(j,masks=(34,38,40))
  costs.append(x.go(setup(f,b).to_bytes()))
  ps+=measure(x);skip|=x.r(G.SKIPMASK)
  a=floats(x,0x257ee8,256)
  assert np.isfinite(a).all()
  peak=max(peak,np.max(np.abs(a)))
 print(name,peak,max(ps),np.mean(costs)*.00015,max(costs)*.00015,skip,flush=True)
 assert peak>0 and not skip and max(ps)<=peak135[15]
print('TWIN two loaded slots PASS')
