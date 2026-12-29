from release107 import *
import hashlib,struct
from dnfw.image import bootstream as bs
from dnfw.mods import platform
from engine import TPC,RPC,BASE,DIR,LAST,COUNT,OFF,PG,RAM,fast81,D
import diff54 as df
import json
sy=json.loads((TEST/'symbols.json').read_text())
data=CANDIDATE.read_bytes()
digest=hashlib.sha256(data).hexdigest();print('HW113a',digest)
assert digest==(TEST/'stage/SHA256SUMS').read_text().split()[0]
b=load(data).container
cf=b.find(3).unpack();dsp=b.find(7).unpack()
prior=load(Path('../builds/HW105/DN2-HW105-OS1.11.syx').read_bytes()).container
d0=prior.find(7).unpack()
for j in [2,4,5,8]:assert b.find(j)==prior.find(j)
assert cf==(OUT/'cf.bin').read_bytes() and dsp==(OUT/'op4.bin').read_bytes()
assert dsp==(TEST/'sections107/section_7_BLOB.bin').read_bytes()
m,parts=platform.split(cf)
ranges=[]
for _,v in parts:
 c=platform.area.CodeChunk.unpack(v);end=c.load+len(c.image)+c.bss
 for lo,hi in ranges:assert c.load>=hi or end<=lo
 ranges.append((c.load,end))
 assert end<=0x47000000
assert (sy['twin_tdm'],sy['_end']) in ranges
assert b''.join(platform.area.CodeChunk.unpack(v).image for _,v in parts).count(b'TWINRO01')>=1
assert struct.unpack_from('>I',m,0x4012095c-0x40000400)[0]==sy['twin_entry']
print('CF region check PASS',len(parts),'chunks, receiver',hex(sy['twin_tdm']),hex(sy['_end']))
print('CF contains 16-entry menu at',hex(cf.index(struct.pack('>16I',0,2,1,3,14,5,11,12,6,7,8,9,10,13,15,4))))
walk=bs.walk(dsp)
assert walk.complete and walk.stopped_at==len(dsp)
assert len(dsp)<1048576
for h in walk.blocks:
 if BASE<=h.target<BASE+32768 or D.SMP_L2_LOAD<=h.target<D.SMP_L2_LOAD+1024 or D.PERC_L2_LOAD<=h.target<0x200d1400:
  assert not (h.target|h.count)&31
assert all(h.target>=BASE+32768 or h.target+h.count<=BASE for h in bs.walk(d0).blocks)
assert not any(bs.read_span(dsp,LAST,0x4000))
assert bs.read_span(dsp,D.SMP_L2_LOAD,6)==df.jump(RPC)
assert bs.read_span(dsp,D.PERC_L2_LOAD,0x11400).count(df.jump(TPC))==1
assert bs.read_span(dsp,BASE,1522)!=bytes(1522)
weights=[]
for version in [d0,dsp]:
 weights.append(struct.unpack('<16I',bs.read_span(version,D.dm_to_load(fast81.COST),64)))
assert weights[0][:15]==weights[1][:15] and weights[0][15]==0 and weights[1][15]==10625
print('Slot weights identical on preexisting engines. TWIN',weights[1][15])
print('SHARC data',len(dsp),'aligned new blocks, module jumps and cold RAM check PASS')
print('No overlaps. Identical bootstrap, metadata, updater, Outbox. PASS')
