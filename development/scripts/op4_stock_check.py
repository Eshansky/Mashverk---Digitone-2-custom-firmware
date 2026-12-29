"""HW13 main OS feature checks against stock and HW12, before flashing."""
from pathlib import Path
import json, hashlib
from dnfw.firmware.load import load
from dnfw.mods import platform, inkey, bootscreen, waverider
from dnfw.waverider import coldfire as cf
out=Path('../benchmarks/op4')
def unpack(fn):
 b=Path('../'+fn).read_bytes()
 fw=load(b).container
 img=fw.find(3)
 raw=img.unpack()
 main,chs=platform.split(raw)
 code={}
 other={}
 for tag,x in chs:
  if tag==platform.area.CODE:
   c=platform.area.CodeChunk.unpack(x)
   assert c.load not in code
   code[c.load]=c.image
  else:other[tag]=x
 print(fn,len(b),len(img.stored),len(raw),'other',[(t,len(b)) for t,b in other.items()])
 return main,code,other,fw.find(7).unpack()
stock,sc,so,_=unpack('firmware/Digitone_II_OS1.11.syx')
prev,pc,po,ph=unpack('builds/HW12/DN2-WAVE-HW12-OS1.11.syx')
main,mc,mo,mh=unpack('builds/OP4-HW13-candidate.syx')
assert ph==mh
print('DSP identical',hashlib.sha256(mh).hexdigest())
spec=bootscreen.SPEC
def restored(addr,n):
 k=addr-cf.BASE
 assert main[k:k+n]==stock[k:k+n]!=prev[k:k+n],hex(addr)
restored(spec['intro_va'],8)
for addr in [cf.MUTE_SITE,cf.MODAPPLY_SITE]:restored(addr,6)
assert mo==so
for key,s in inkey.SPECS.items():
 addr=s['code']['va']
 assert addr in pc
 if key=='arpscale':assert mc[addr]==pc[addr]
 else:assert addr not in mc
 for e in s['edits']:
  n=len(e['new'])//2
  if key=='degreetranspose':restored(e['va'],n)
  else:
   k=e['va']-cf.BASE
   assert main[k:k+n]==prev[k:k+n]==bytes.fromhex(e['new'])
 print(key,len(s['edits']),'sites checked')
assert set(pc)-set(mc)=={spec['load'],inkey.SPECS['degreetranspose']['code']['va']}
for a in pc:print(hex(a),len(pc[a]),len(mc.get(a,b'')))
sy=json.loads((out/'hw13/symbols.json').read_text())
assert not [k for k in sy if k.startswith(('tn_','pf_'))]
for pat in (b'PERFORM\0',b'TUNING\0'):
 assert all(pat not in x for x in mc.values())
print('Stock intro, modulation and frame copy restored. No custom animation, PERFORM or tuning modules.')
