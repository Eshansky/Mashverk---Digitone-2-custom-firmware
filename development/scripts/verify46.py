from motion45_test import *
def patch(cmode=0,rmode=0):
 v=sc.defaults.copy()
 v[16:]=[0,0,64,cmode,0,1,1,96,127,0,64,rmode,127,0,2,96]
 return v
def check(v,n,**kw):
 x,rows=playvoice(v,n,**kw)
 return [round(a[4],4) for a,b in rows],[round(a[9],5) for a,b in rows]
base=playvoice(patch(),12)[0]
v=patch(3,4);v[23]=v[31]=64
assert playvoice(v,12)[0]==base
print('zero independent depths exact',flush=True)
for k,exp in [(1,[.5,1,1,.5,0,0,0,0]),(2,[.5,1,1,1,1,.5,0,0]),(3,[.5,1,1,.5,0,.5,1,1])]:
 c,r=check(patch(k),8,off=5)
 print('curve',k,c,flush=True)
 assert c==exp
v=patch(3,2);v[29]=1
c,r=check(v,17)
assert [i for i in range(1,len(r)) if r[i]!=r[i-1]]==[4,9,14],r
r=check(patch(0,1),10,trigs=(0,3,7))[1]
assert [i for i in range(1,len(r)) if r[i]!=r[i-1]]==[3,7],r
r=check(patch(0,2),66)[1]
assert [i for i in range(1,len(r)) if r[i]!=r[i-1]]==[31,63],r
print('TRIG STEP LINK OK',flush=True)
s=check(patch(0,3),6)[1]
assert 0<abs(s[0])<abs(s[-1])<abs(r[0])
w=check(patch(0,4),7,trigs=tuple(range(7)))[1]
assert w[1]!=r[1] and all(abs(x)<=1 for x in w)
print('SMTH WALK OK',flush=True)
for mode in [0,1]:
 for j,k in enumerate([3,4,5,6,12,13,14,15,0,7,8,8,9,2],1):
  v=patch(0 if mode else 1,1 if mode else 0)
  v[22+mode*8]=j
  v[23+mode*8]=32 if k==6 or k==7 else 90
  v[6]=v[7]=v[13]=64;v[15]=45
  q=playvoice(v,2)[1][0][1]
  v[23+mode*8]=64
  z=playvoice(v,2)[1][0][1]
  assert q[k]!=z[k],(mode,j,k,q[k],z[k])
  assert all(q[l]==z[l] for l in range(16) if l!=k)
 print('isolated destinations',mode,flush=True)
for v in ([0]*32,sc.top):
 playvoice(v,7)
print('MOTION PASS')
