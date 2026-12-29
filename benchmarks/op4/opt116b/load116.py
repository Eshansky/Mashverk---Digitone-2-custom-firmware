"""Measure and verify the complete renderer, including the common voice and insert paths."""
from compare116 import *
import candidate116 as fw
import csv
print('HW116',hashlib.sha256(fw.syx.read_bytes()).hexdigest(),flush=True)
assert fw.dsp==code and os.getenv('BOOT116')
def default_profile():
 from pathcost import profile
 profile(new,base.dsp)
 profile(chosen,code)
def baseline(t,n,d,m):
 a,b=new(),chosen(); x,y=capture(a),capture(b)
 arr=[]; seen=set()
 for j in range(96):
  changes={}
  if m=='morph':changes['params']=[*init[0][:4],7,56,105,121,*init[0][8:]]
  elif m=='sparse':changes['params']=[*init[1][:8],127,0,42,0,0,0,0,0]
  pkt=packet(t,j,n,fx=default if d else None,**changes)
  l=meter(a,pkt);r=meter(b,pkt)
  master,tracks=verify(a,b,x,y)
  seen.update(np.where(np.any(tracks,axis=1))[0].tolist())
  arr.append([cycles(l)*.00015,cycles(r)*.00015])
  rows.append([t,n,d,m,j,cycles(l),cycles(r),*arr[-1],l[0],r[0],l[-1],r[-1]])
 assert len(seen)==n
 av=np.mean(arr[32:],axis=0);pk=np.max(arr,axis=0)
 assert av[1]<av[0] and pk[1]<=pk[0]
 if m=='init':
  old=json.loads((base.p/'loads.json').read_text())[str((t,n,d))]
  assert np.allclose(np.array(arr)[:,0],np.array(old)*.00015,rtol=0,atol=1e-8)
 print(t,n,'disp' if d else 'bypass',m,'mean',av.round(3),'peak',pk.round(3),'PASS',flush=True)
if __name__=='__main__':
 default_profile()
 rows=[]
 for t in (16,17):
  for n in (16,8,1):
   for d in (False,True):baseline(t,n,d,'init')
  for d in (False,True):baseline(t,16,d,'morph' if t==16 else 'sparse')
 with (home/'load.csv').open('w') as f:
  w=csv.writer(f)
  w.writerow(['syn','voices','disperser','patch','block','cycles115','cycles116','pct115','pct116','ins115','ins116','l2_115','l2_116']);w.writerows(rows)
 print(len(rows),'pairs, before/after tracks and main bit-exact, 0 skips, initial load reproduced PASS')
