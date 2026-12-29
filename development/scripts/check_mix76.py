"""Compare the WAVETONE slots and the hardware-facing outputs of the two builds."""
import struct,json,hashlib
from pathlib import Path
src=Path('../builds/HW76/checks')
def rows(name):
 return [json.loads(l) for l in (src/(name+'-detail-16.log')).read_text().splitlines() if l.startswith('{')]
def unpack(r,key,typ):
 v=bytes.fromhex(r[key])
 return struct.unpack('<%d%s'%(len(v)//4,typ),v)
def diff(x,y):return [i for i,(l,r) in enumerate(zip(x,y)) if l!=r]
def audio(i):
 unit=i%512//16*2+i%16-14
 return i%16 not in (14,15) or not (unit==18 or 23<=unit<=55 or unit==63)
a,b,c=[rows(x) for x in ('75-wtmix','76-wtmix','75-wtctrl')]
print('blocks',len(a),len(b),len(c))
assert len(a)==len(b)==len(c)==6
assert len({x['dac'] for x in a})>1
changed=0
for x,y,z in zip(a,b,c):
 f,g,h=[unpack(r,'wt12','f') for r in (x,y,z)]
 same=[x['wt12']==z['wt12'],y['wt12']==z['wt12']]
 err=max(abs(l-r) for l,r in zip(f,g))
 dac=[unpack(r,'dac','I') for r in (x,y)]
 tdm=[unpack(r,'tdm','I') for r in (x,y)]
 m=diff(*tdm)
 assert x['b']==y['b']==z['b']
 assert not (x['skips'] or y['skips'] or z['skips'])
 assert x['types']==y['types'] and diff(y['types'],z['types'])==[8,9]
 assert diff(x['pcm'],y['pcm']) in ([],[12]) and diff(x['after'],y['after']) in ([],[12])
 for row in (x,y,z):
  assert hashlib.sha256(bytes.fromhex(row['wt12'])).hexdigest()==row['pcm'][12]
 assert g==h and err<=1/32768 and len(diff(f,g))<=1
 changed+=len(diff(f,g))
 assert dac[0]==dac[1] and len(dac[0])==128
 assert all(len(v)==1024 for v in tdm)
 assert all(not audio(i) and tdm[0][i]>>24==tdm[1][i]>>24==0xa5 for i in m)
 print(x['b'],'deltas',diff(x['pcm'],y['pcm']),diff(x['after'],y['after']),'control match',same,'WT sample delta',len(diff(f,g)),err,'DAC',len(diff(*dac)),'TDM audio',len([i for i in m if audio(i)]),'other words',len(m))
 if x['b']==2:print([(i,f[i],g[i],h[i]) for i in diff(f,g)[:6]])
print('Changed WAVETONE samples',changed,'of 192. DAC and TDM audio identical. PASS')
