from pathlib import Path
exec(Path(__file__).with_name('ui.py').read_text().split("exec(compile(source")[0])
exec(source[:source.index('# Actual FX vector')])
src=Path('scripts/track_eq70_test.py').read_text()
exec(src[src.index('constant(0x40030e66'):src.index('assert ids()==')])
exec((y/'ui.py').read_text().split('import zlib\ndef show')[1].split('def ids()')[0].join(['import zlib\ndef show','']).replace('handler()','rd(vt+16)'))
from fx100 import filters
for k in range(3):
 u.mem_write(snd+223,bytes([8+k]))
 print(ids())
 assert ids()==[45,46,47,48,393+3*k,394+3*k,395+3*k,49]
 for j,v in zip(ids(),[12,67,80,43]+[t[3]for t in filters[k]]+[74]):
  call(0x40037b74,ps,j,v<<8,0,0,1,1)
  assert (call(0x4006538e,view,j,ps+3500)&65535)==v<<8,(j,v)
 show('flt'+str(k))
 assert page(1)==13 and page(0)==12
import json
gr=[]
for k in range(3):
 u.mem_write(snd+223,bytes([8+k]))
 for j,v in zip(ids(),[12,67,80,43]+[t[3]for t in filters[k]]+[74]):
  call(0x40037b74,ps,j,v<<8,0,0,1,1)
 gr.append(sorted(pixels(rd(vt+16))))
(y/'filter_pixels.json').write_text(json.dumps(gr))
print(file.name,hashlib.sha256(file.read_bytes()).hexdigest())
# The lower graphs may change only inside E..G. Keep ADSR, ENV, LEV, caption and dots.
verify=[]
for k in range(3):
 u.mem_write(snd+223,bytes([8+k]))
 static=set(map(tuple,gr[k]))
 def changed(values):
  for j,v in zip(ids()[4:7],values):
   call(0x40037b74,ps,j,v<<8,0,0,1,1)
  screen=pixels(rd(vt+16))
  assert all(21<=x<=96 and 7<=z<26 for x,z in screen^static),(k,values,sorted(screen^static)[:15])
  return frozenset(screen)
 m=[]
 for j in range(3):
  seen=set()
  for v in (0,32,64,96,127):
   vals=[a[3] for a in filters[k]]
   vals[j]=v;seen.add(changed(vals))
  assert len(seen)>=4,(k,j,len(seen))
  m.append(len(seen))
 for val in range(8):changed([127 if val&(1<<j) else 0 for j in range(3)])
 print('FLTR',k,'distinct edits',m,'ADSR, labels, ENV and dots stable PASS')
 verify.append(sorted(changed([[62,71,91],[38,101,110],[72,90,44]][k])))
(y/'filter_examples134.json').write_text(json.dumps(verify))

# Reference crop is rendered directly via the OS Multimode page with its regular cells.
ref=set(map(tuple,json.loads((y/'fltr-stock0.json').read_text())))
def frame(l,r):
 return {(x,z)for x in range(l,r+1)for z in range(7,24)if (x==l or x==r)!=(z==7 or z==23)}
def edge(p,l,r):
 return {(x,z)for x,z in p if l<=x<=r and 7<=z<=23 and (x in (l,r)or z in (7,23))}
assert edge(ref,21,71)==frame(21,71)
for i,(l,r) in enumerate([(47,97),(21,97),(21,71)]):
 for bank in (gr,verify):
  assert edge(bank[i],l,r)==frame(l,r)
print('PASS Multimode frame height, corners, margins and width for 2/3 controls')
