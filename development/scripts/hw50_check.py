from hw50_summary import *
from dnfw.firmware.load import load
from collections import Counter
import struct
def compare(name,n):
 a,b='ref-'+str(name),'new-'+str(name)
 x,y=rows(a),rows(b)
 aa,bb=hashes(a),hashes(b)
 assert len(aa)==len(bb)==len(x)==len(y)==n,(name,len(x),len(y))
 for i,(r,s,h,j) in enumerate(zip(x,y,aa,bb)):
  assert r['b']==s['b']==i
  assert len(h)==len(j)==22
  assert h[:20]==j[:20] and h[21:]==j[21:],(name,i,[q for q in range(22) if h[q]!=j[q]])
  for key in ('dry','pcm','trigger','stock_note_cells'):assert r[key]==s[key],(name,i,key)
  assert not any(v[k] for v in [r,s] for k in ('skips','bad_raw','bad_post'))
  assert s['load']<100
 def tdm(t):return struct.unpack('<%dI'%(1024*n),(p/(t+'.tdm')).read_bytes())
 for k,(u,v) in enumerate(zip(tdm(a),tdm(b))):
  if u==v:continue
  unit=k%512//16*2+k%16-14
  assert k%16 in (14,15) and (unit==18 or 23<=unit<=55 or unit==63) and u>>24==v>>24==0xa5,(name,k,u,v)
 peaks=[max(r['load'] for r in d) for d in (x,y)]
 print(name,*peaks,round(peaks[0]-peaks[1],3),[max([0]+r['voice']) for r in y],flush=True)
 return peaks
if __name__=='__main__':
 for k in [0,1,2,3,*range(5,14),'mixed','stock1','stock2','stock3','stockswap','fm8']:
  try:compare(k,6 if k in (13,'mixed','stockswap') else 5 if isinstance(k,str) else 4)
  except AssertionError as e:print('problem',e)
