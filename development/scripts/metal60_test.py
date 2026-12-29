from ana_test import *
import drum_layout as dr,sys
k=int(sys.argv[1])
orig=h.set_mnm
def controls(t,p):
 orig(6,p);h.mem.put(M.FRAME+148,12)
h.set_mnm=controls
w.slots=dr.slots;w.raw=dr.raw
def test(e=0,f=0,g=0,n=7,motion=False):
 v=dr.defaults[2].copy()
 v[1]=k;v[12:15]=[e,f,g];v[8]=0;v[2]=90
 states=[]
 def cap(st):
  def val(i):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+i*4)))[0]
  states.append((tuple(val(128+i) for i in range(16,22)),tuple(val(i) for i in range(20,26)),val(135)))
 seq=[v.copy() for i in range(n)]
 if motion:
  for i,q in enumerate(seq):
   q[12]=127 if i%2==0 else 0
   q[14]=i*3
 x,_=play(mem,v,n,trigs=(0,8,16,24),capture=cap,changes=seq)
 assert max(map(abs,x))<1 and all(math.isfinite(a) for a in x)
 return x,states
a,st=test();b,sf=test(f=127);c,sg=test(g=127);d,se=test(e=127)
assert all(x[0]==(0.,)*6 for x in st)
assert len(set(tuple(x) for x in (a,b,c,d)))==4
assert st[0][1][0]==sg[0][1][0] and st[0][1][1]!=sg[0][1][1]
assert all(abs(z)<=.035001 for z in se[0][0])
assert all(z[0]==se[0][0] for z in se)
x,s=test(n=32,motion=True)
for j in range(0,32,8):
 assert all(z[0]==s[j][0] for z in s[j:j+8])
 assert s[j][1][1]!=s[j+1][1][1]
assert len(set(z[0] for z in s))==4
print(dr.metal_f[k],'delta',max(abs(i-j) for i,j in zip(a,b)), 'INHM',sg[0][1][:2],flush=True)
print('RAND latch, 4 strikes, live INHM and TYPE F PASS')
