from wave_test import *

import sys
dest=out/'hw12'
def test(name,controls):
 changes=[];rows=[]
 for d,m,s,b in controls:
  x=w.defaults.copy();x[9]=s;x[12:16]=[b,m,64,d];x[22]=0;changes.append(x)
 def capture(st):
  def val(k):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*k)))[0]
  r=dict(freq=val(32),ratio=val(34)/val(32),mix=val(13),sync=val(33),a=[val(62+i)*val(39) for i in range(32)],b=[val(95+i) for i in range(32)])
  d,m,s,b=controls[len(rows)]
  assert abs(1200*math.log2(r['ratio'])-100*(w.raw(15,d)/256-64))<1,(d,r['ratio'])
  anchors=[0,18,36,54,73,91,109,127]
  target=1+s/18 if s<=54 else 4+(s-54)/19 if s<73 else 5+(s-73)/18
  if s in anchors:assert r['sync']==1+anchors.index(s),(s,r['sync'])
  assert abs(r['sync']-target)<.00001
  assert abs(r['mix']-(m/128 if m<=64 else .5+(m-64)/126))<.000001
  if rows:assert rows[0]['a']==r['a']
  if m:
   assert val(127)==val(95)
   hz=val(34)*val(33)
   if hz<=.4:assert max(map(abs,r['b']))>.1
   elif hz>=.5:assert max(map(abs,r['b']))==0
  rows.append(r)
 pcm,steps=play(mem,changes[0],len(changes),changes=changes,capture=capture)
 (dest/(name+'.json')).write_text(json.dumps(dict(pcm=pcm,rows=rows,controls=controls)))
 print(name,len(rows),'frames, cost',max(steps),steps[:3],flush=True)
 return rows
if sys.argv[1:] and sys.argv[1]=='all':
 rows=test('continuous',[(j,127,j,j) for j in range(128)])
 for r in rows:
  f=r['freq']*r['ratio']*r['sync']
  if f>.102:
   gain=max(0,min(1,5-10*f))
   assert max(abs(x-gain*.46*math.sin(math.tau*k/32)) for k,x in enumerate(r['b']))<1e-6
 print('All SYNC positions, exact integer ratios, TUNE2 and taper OK')
elif sys.argv[1:] and sys.argv[1]=='wav':
 rows=test('wav',[(64,127,0,j) for j in range(128)])
 assert len(set(tuple(r['b']) for r in rows))==128
 print('128 unique WAV positions at fixed C4')
else:
 test('osc2',[(64,127,0,j) for j in (0,42,84,127)]+[(64,127,j,0) for j in [0,18,36,54,73,91,109,127]]+[(d,64,0,84) for d in [0,24,51.93,52,63.99,64,64.01,64.07,76.07,103,116,127]])
 def single(mix,base=90,det=64,sync=0,wav=84,lev=64):
  v=w.defaults.copy();v[0]=base;v[9]=sync;v[12:16]=[wav,mix,lev,det];v[22]=0
  return play(mem,v,3)[0]
 a=single(0);b=single(127);mid=single(64)
 assert a==single(0,det=127,sync=127,wav=127)
 assert max(abs(x-y) for x,y in zip(b,single(127,0)))<1e-6
 assert max(abs((x+y)/2-z) for x,y,z in zip(a,b,mid))<1e-6
 print('MIX 0 isolates SPEC, MIX 127 isolates OSC2 and MIX 64 = 50/50')
 for lev in (0,32,127):
  gain=lev/64 if lev<=64 else 1+.42*(lev-64)/64
  assert single(0,lev=lev)==a
  z=single(127,lev=lev)
  err=max(abs(x*gain-y) for x,y in zip(b,z))
  assert err<1e-6,(lev,err)
 print('OSC2 gain 0,32,64,127 validated on audio. OSC1 unchanged')
 changes=[];freq=[]
 for t in (0,-12.34,-.50,-.01,.01,.50,12.34):
  v=w.defaults.copy();v[8]+=t;changes.append(v)
 def capture(st):
  def val(k):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*k)))[0]
  q=w.raw(8,changes[len(freq)][8])/256-64
  assert val(8)==q,(val(8),q)
  freq.append(val(32))
  err=1200*math.log2(freq[-1]/freq[0])-100*q
  assert abs(err)<1,(q,err)
  print(q,freq[-1]*48000,err)
 play(mem,changes[0],len(changes),changes=changes,capture=capture)
 print('Fractional pitch on held note OK')
