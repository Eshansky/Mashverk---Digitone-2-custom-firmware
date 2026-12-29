from hw51_summary import *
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

scenarios={'direct':5,'busy':6,'edge':8,'unique':8,'shared':8,'alternate':8,'mixed':6}
def check():
 for k,n in scenarios.items():
  compare(k,n)
  assert all(s["load"]<=r["load"]+.2 for r,s in zip(rows('ref-'+k),rows('new-'+k))) or k in ('unique','edge','alternate','busy')
 for mode in ('base12','base16','static','busy10','busy16'):
  test=rows('stress/'+mode)
  assert len(test)==5 and all(not (d['bad_post'] or d['bad_raw']) for d in test)
  for i,d in enumerate(test):
   assert d['mask'].bit_count()==d['skips']-(test[i-1]['skips'] if i else 0)
  if mode!='busy16':
   assert test[-1]['skips']==0 and max(d['load'] for d in test)<100
  print(mode,max(d['load'] for d in test),test[-1]['skips'])
if __name__=='__main__':check()
