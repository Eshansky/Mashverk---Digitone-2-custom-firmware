"""Reweight only the two fixed-cost entries in the HW116 DSP and kit selector."""
from pathlib import Path
import hashlib,json,csv,struct
from dnfw.firmware.load import load
from dnfw.waverider import dsp as D
from dnfw.perc import costs as C
from dnfw.image import bootstream as bs
from dnfw.osport.port import assemble
from dnfw.mods import platform
from dnfw import safety
from build94 import STOCK
assert __debug__
p=Path(__file__).resolve().parent
v=p.parent/'v115'
old=p.parents[2]/'builds/HW116/DN2-HW116-OS1.11.syx'
sha=lambda buf:hashlib.sha256(buf).hexdigest()
digest=sha(old.read_bytes())
assert digest=='d313a2363494d855dd46e13169921e138cef0d6d99965d3c6980786d9cc33162'
before=load(old.read_bytes()).container
cf=before.find(3).unpack();dsp=before.find(7).unpack()
assert cf==(v/'cf/cf.bin').read_bytes() and dsp==(p.parent/'opt116b/final7.bin').read_bytes()
loc=D.dm_to_load(D.GRAN_STATE_DM+0x700)
guard=D.WORST_DDR+C.MNM_BASE*4
sym=json.loads((v/'cf/hw41/symbols.json').read_text())
prev=struct.unpack('<18I',bs.read_span(dsp,loc,72))
assert prev[16:]==(15000,17500)
def calc():
 res={}
 for name,amount in [('calibration',1124),('edge',1024)]:
  log=(p/(name+'.log')).read_text();assert digest in log and log.strip().endswith('PASS')
  rows=list(csv.DictReader((p/(name+'.csv')).open()));assert len(rows)==amount
  for row in rows:
   cs=[int(row['cost'+str(i)]) for i in range(16) if row['cost'+str(i)]]
   assert min(cs)>0 and max(cs)==int(row['peak'])
   key=int(row['id'])
   res[key]=max(res.get(key,0),max(cs))
 assert set(res)=={16,17}
 return res
def weights():
 peak=calc()
 return prev[:16]+tuple((5*peak[k]+3)//4 for k in [16,17])
def cftable(raw):
 head,parts=platform.split(raw)
 blocks=[platform.area.CodeChunk.unpack(q) for tag,q in parts if tag==platform.area.CODE]
 add=sym['gr_weight']
 tab,=[z.image[add-z.load:add-z.load+72] for z in blocks if z.load<=add and add+72<=z.load+len(z.image)]
 return struct.unpack('>18I',tab)
def validate(out):
 main=out.find(3).unpack();sh=out.find(7).unpack()
 w=weights()
 assert cftable(main)==w and cftable(cf)==prev
 assert len(main)==len(cf) and len(sh)==len(dsp)
 assert cf.count(struct.pack('>18I',*prev))==1
 assert cf.replace(struct.pack('>18I',*prev),struct.pack('>18I',*w))==main
 assert bs.read_span(sh,loc,72)==struct.pack('<18I',*w)
 back=bytearray(sh);bs.write_span(back,loc+64,struct.pack('<II',*prev[-2:]))
 assert bytes(back)==dsp
 assert bs.read_span(sh,guard,72)==bs.read_span(dsp,guard,72)
 assert struct.unpack('<II',bs.read_span(sh,guard+64,8))==(12000,14000)
 assert bytes.fromhex('0c8000055f006394') in main
 assert all(out.find(k)==before.find(k)for k in (2,4,5,8))
 print('SHARC and ColdFire only fixed 16/17 updated. Guard unchanged including 12000,14000. Budget 352000 intact.')
if __name__=='__main__':
 w=weights()
 print('HW116',digest,'peak',calc(),'new fixed table',w)
 main=cf.replace(struct.pack('>18I',*prev),struct.pack('>18I',*w))
 data=bytearray(dsp);bs.write_span(data,loc+64,struct.pack('<II',*w[-2:]))
 raw=assemble(STOCK.read_bytes(),main,D._finish(data));out=load(raw).container
 validate(out)
 assert out.find(3).unpack()==main and out.find(7).unpack()==bytes(data)
 ok,details=safety.report(safety.preflight(load(STOCK.read_bytes()),raw))
 print(details);assert ok
 (p/'stage').mkdir(exist_ok=True)
 pkg=p/'stage/DN2-HW117-OS1.11.syx';pkg.write_bytes(raw)
 (p/'stage/SHA256SUMS').write_text(sha(raw)+'  '+pkg.name+'\n')
 (p/'cf.bin').write_bytes(main);(p/'final7.bin').write_bytes(data)
 print(pkg.name,len(raw),sha(raw),'preflight PASS')
