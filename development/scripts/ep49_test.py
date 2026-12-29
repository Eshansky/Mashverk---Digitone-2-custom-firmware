from ana_test import *
import drum_layout as dr,sys
w.slots=dr.slots[:16];w.raw=dr.epraw
orig=h.set_mnm
def run(v,vel,n=12,off=999,trigs=(0,)):
 def init(t,c):
  orig(13,c);h._half(52,vel<<8)
 h.set_mnm=init
 rows=[]
 def inspect(s):
  def val(i):return struct.unpack('<f',struct.pack('<I',word(s,dsp.MNM_RENDER_DM+512+4*i) or 0))[0]
  rows.append([val(i) for i in range(14)])
 x,c=play(mem,v,n,trigs=trigs,off=off,capture=inspect)
 assert abs(rows[0][8]-vel/127)<.00001,rows[0]
 assert max(map(abs,x))<=.941 and all(map(math.isfinite,x))
 return x,rows
if __name__=='__main__':
 v=dr.defaults[3].copy()
 if len(sys.argv)>1:
  v[1]=int(sys.argv[1]);vel=int(sys.argv[2])
  x,r=run(v,vel,int(sys.argv[3]),off=450)
  print(max(map(abs,x)),x[:5],r[-1])
  Path(f'../builds/HW49/checks/ep{v[1]}-{vel}.pcm').write_bytes(struct.pack('<%df'%len(x),*x))
 else:
  base,r=run(v,105,14,off=6)
  print(base[:6],r[0],r[-1],flush=True)
  for j in range(16):
   q=v.copy();q[j]=1 if j==1 else 127
   x,s=run(q,105,14,off=6)
   delta=max(abs(a-b) for a,b in zip(base,x))
   print(j,dr.labels[3][j],delta,flush=True)
   assert delta>0
  for t in (0,1):
   v[1]=t
   assert run(v,30)[0]!=run(v,119)[0]
   z=v.copy();z[7]=0
   assert run(z,30)[0]==run(z,119)[0]
   for b in (0,127):
    q=[b]*16;q[1]=t
    run(q,127,16,off=5,trigs=(0,8))
  print('EP PASS')
