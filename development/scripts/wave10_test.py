from wave_test import *
from wave_osc2 import cents
import sys
dest=out/'hw10'
def test(name,controls):
 changes=[];rows=[]
 for d,m,s,b in controls:
  x=w.defaults.copy();x[12:16]=[d,m,s,b];x[22]=0;changes.append(x)
 def capture(st):
  def val(k):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*k)))[0]
  r=dict(freq=val(32),ratio=val(34)/val(32),mix=val(13),sync=val(33),a=[val(62+i)*val(39) for i in range(32)],b=[val(95+i) for i in range(32)])
  d,m,s,b=controls[len(rows)]
  assert abs(1200*math.log2(r['ratio'])-cents(d))<1,(d,r['ratio'])
  assert abs(r['sync']-1-7*s/127)<.00001
  assert abs(r['mix']-(m/128 if m<=64 else .5+(m-64)/126))<.000001
  if rows:assert rows[0]['a']==r['a']
  if m:assert max(map(abs,r['b']))>.1 and val(127)==val(95)
  rows.append(r)
 pcm,steps=play(mem,changes[0],len(changes),changes=changes,capture=capture)
 (dest/(name+'.json')).write_text(json.dumps(dict(pcm=pcm,rows=rows,controls=controls)))
 print(name,len(rows),'frames, cost',max(steps),steps[:3],flush=True)
 return rows
if sys.argv[1:] and sys.argv[1]=='all':
 rows=test('continuous',[(j,127,j,j) for j in range(128)])
 for r in rows:
  if r['freq']*r['ratio']*r['sync']>.102:
   assert max(abs(x-.46*math.sin(math.tau*k/32)) for k,x in enumerate(r['b']))<1e-6
 print('High frequency taper OK')
elif sys.argv[1:] and sys.argv[1]=='wav':
 rows=test('wav',[(64,127,0,j) for j in range(128)])
 assert len(set(tuple(r['b']) for r in rows))==128
 print('128 unique WAV positions at fixed C4')
else:
 test('osc2',[(64,127,0,j) for j in (0,42,84,127)]+[(64,127,j,0) for j in [32,64,96,127]]+[(d,64,0,84) for d in [0,24,52,64,71,103,116,127]])
 def single(mix,base=90,det=64,sync=0,wav=84):
  v=w.defaults.copy();v[0]=base;v[12:16]=[det,mix,sync,wav];v[22]=0
  return play(mem,v,3)[0]
 a=single(0);b=single(127);mid=single(64)
 assert a==single(0,det=127,sync=127,wav=127)
 assert max(abs(x-y) for x,y in zip(b,single(127,0)))<1e-6
 assert max(abs((x+y)/2-z) for x,y,z in zip(a,b,mid))<1e-6
 print('MIX 0 isolates SPEC, MIX 127 isolates OSC2 and MIX 64 = 50/50')
