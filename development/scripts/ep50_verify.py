"""Verify the DSP experiment. Compare audio and allow only tagged guard telemetry."""
from pathlib import Path
import collections,json,struct
from dnfw.firmware.load import load
p=Path('../benchmarks/ep50')
old=load(Path('../builds/HW49/DN2-HW49-OS1.11.syx').read_bytes()).container.find(7).unpack()
assert old==(p/'ref2/op4.bin').read_bytes()
assert '8192 samples identical' in (p/'ab.log').read_text()
def rows(t):
 data=[json.loads(l) for l in (p/(t+'.log')).read_text().splitlines() if l.startswith('{')]
 assert [r['b'] for r in data]==list(range(6)),t
 assert all(not (r['bad_post'] or r['bad_raw'] or r['skips']) for r in data)
 return data
def perf(d):
 b=max(d,key=lambda r:r['cycles'])
 return b['load'],b['DDR'],sum(b['voice']),b['b']
def hashes(t):
 lines=[l.split()[1:] for l in (p/(t+'.hash')).read_text().splitlines()]
 assert len(lines)==6 and all(len(l)==22 for l in lines)
 return lines
def tdm(t):return struct.unpack('<6144I',(p/(t+'.tdm')).read_bytes())
def histogram(t,b):
 c=collections.Counter()
 for l in (p/(t+str(b)+'.tsv')).read_text().splitlines():
  stage,op,addr,n=l.split()
  c[stage]+=int(n)
 return dict(c)
for scene in ['ep','mix','var']:
 a,b=['ok'+scene+t for t in ('ref2','half_l1par')]
 x,y=rows(a),rows(b)
 print(scene,perf(x),perf(y))
 for r,s,i,j in zip(x,y,hashes(a),hashes(b)):
  for k in ('dry','pcm','stock_note_cells','trigger'):assert r[k]==s[k],(scene,r['b'],k)
  assert i[:20]==j[:20] and i[21:]==j[21:],(scene,r['b'],[k for k in range(22) if i[k]!=j[k]])
  assert s['load']<100
  for t,d in [(a,r),(b,s)]:assert sum(histogram(t,d['b']).values())==d['DDR']
 for k,(u,v) in enumerate(zip(tdm(a),tdm(b))):
  if u==v:continue
  unit=k%512//16*2+k%16-14
  assert k%16 in (14,15) and (unit==18 or 23<=unit<=55 or unit==63) and u>>24==v>>24==0xa5,(k,u,v)
 print(histogram(a,5),histogram(b,5))
 if scene=='ep':
  assert x==rows('ctrl')
  for r,s in zip(x,rows('par')):assert r['dry']==s['dry'] and r['pcm']==s['pcm']
  assert hashes(a)[5][19]==hashes(b)[5][19]
  print('parallel alone',perf(rows('par')))
print('PASS')
