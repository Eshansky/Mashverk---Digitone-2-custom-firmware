"""All note slots routed to track 1, or routed in two groups of 8 to tracks 1 and 2."""
from timed118 import *
import candidate118 as fw
import csv,struct
def run(k,disp,n):
 a=Run(hw117);b=Run(fw)
 ty=k if k!=18 else [16]*8+[17]*8
 va,vb=capture(a.x),capture(b.x);hist=[];peak=0
 for j in range(112):
  raw=bytearray(scene(ty,j,n,'init',disp))
  for i in range(n):struct.pack_into('<H',raw,0xa5a+2*i,0 if k!=18 else i//8)
  old=a.go(raw);c=b.go(raw)
  assert old==c and not b.r(G.SKIPS) and len(measure(b))==n
  assert not b.r(G.BLOWN_COUNT)
  main,voices=verify(a.x,b.x,va,vb);peak=max(peak,np.max(abs(main)))
  actual=np.count_nonzero(np.any(voices,axis=1))
  if j>=16:
   assert actual==n
   assert sum((b.r(0x200de000+256*i)&0xf000)==0x5000 and b.r(0x200de008+256*i)==1 for i in range(n))==(n if disp else 0)
  hist.append(c)
  out.writerow([k,n,int(disp),j,c,round(c*100/P,4),b.r(G.SKIPS),actual])
 assert peak>0
 print(k,n,'DISP' if disp else 'BYPASS','mean and peak',round(np.mean(hist[32:])*100/P,3),round(max(hist)*100/P,3),'peak signal',round(float(peak),4),'all audible no skips bit exact PASS',flush=True)
print('HW118',hashlib.sha256(fw.syx.read_bytes()).hexdigest())
with open(p/'chords.csv','w')as f:
 out=csv.writer(f);out.writerow('machine voices disp block cycles load skips active'.split())
 for k in (16,17,18):
  for n in ([16,8] if k!=18 else [16]):
   for fx in (False,True):run(k,fx,n)
print('Chord routing PASS')
