from pathlib import Path
from dnfw.osport.port import assemble
from dnfw.mods import platform
from dnfw.firmware.load import load
from dnfw import safety
from build94 import STOCK
import json,hashlib,struct
p=Path(__file__).resolve().parent
sha=lambda x:hashlib.sha256(x).hexdigest()
prev=load((p.parents[2]/'builds/HW126/DN2-HW126-OS1.11.syx').read_bytes()).container
sy=json.loads((p/'symbols.json').read_text())
ui=json.loads((p/'cf/hw41/symbols.json').read_text())
cf=(p/'cf/cf.bin').read_bytes()
main,parts=platform.split(cf)
be=lambda v:struct.pack('>I',v)
assert len(parts)==8
code=(p/'twin.bin').read_bytes()
assert be(ui['wr_poll']) in code and len(code)==sy['_data_end']-sy['twin_tdm']
assert code.count(be(0x4012c780)) == 2
patch=bytearray(main)
for pc,oldval,name in [(0x4012095c,0x40126a0c,'twin_entry'),(0x4002e466,ui['wr_poll'],'twin_poll')]:
 at=pc-platform.BASE
 assert main[at:at+4]==be(oldval) and main[at-2:at] in (b'\x4e\xf9',b'\x4e\xb9')
 patch[at:at+4]=be(sy[name])
parts.append((platform.area.CODE,platform.area.CodeChunk(sy['twin_tdm'],code,sy['_end']-sy['_data_end']).pack()))
spans=[]
for t,v in parts:
 c=platform.area.CodeChunk.unpack(v)
 lo=c.load;hi=lo+len(c.image)+c.bss
 assert t==platform.area.CODE and hi<0x47000000 and all(a>=hi or b<=lo for a,b in spans)
 spans.append((lo,hi))
 if lo==0x46ac0000:
  assert be(sy['shown109']) in c.image and (be(sy['ready109']-4) in c.image or be(sy['ready109']) in c.image)
print('CF ranges',[tuple(map(hex,s)) for s in spans],flush=True)
import brand146
brand146.install(patch,parts)
cf=platform.join(bytes(patch),parts)
assert dict(platform.split(cf)[1])[b'ANIZ']==dict(parts)[b'ANIZ']
for addr,part in platform.runtime(cf):
 if platform.RUNTIME_VA <= addr < platform.DATA_LIMIT:assert addr+len(part)<=platform.DATA_LIMIT
print('runtime',hex(platform.RUNTIME_VA),hex(platform.DATA_LIMIT))
dsp=(p/'final7.bin').read_bytes()
(p/'cf.bin').write_bytes(cf)
for d in ('stage','sections107'):(p/d).mkdir(exist_ok=True)
(p/'sections107/section_7_BLOB.bin').write_bytes(dsp)
oldtable=json.loads((p.parent/'machines123/cf/hw41/symbols.json').read_text())['gr_weight']
def costs(img,adr,n):
 z,=[i for t,area in platform.split(img)[1] if t==platform.area.CODE for i in (platform.area.CodeChunk.unpack(area),) if i.load<=adr<i.load+len(i.image)]
 return z.image[adr-z.load:adr-z.load+n]
from settings135 import fixed135
original=costs(prev.find(3).unpack(),oldtable,72)
assert original[48:52]==be(8950)
assert costs(cf,ui['gr_weight'],88)==original[:20]+b''.join(be(fixed135[i])for i in range(5,22))
# The additional BUS count makes the old bls.s a bls.w to the same accept block.
guard=costs(cf,ui['gr_allowed'],ui['gr_visible']-ui['gr_allowed'])
assert guard[0xcc:0xd6]==bytes.fromhex('0c80')+be(352000)+bytes.fromhex('6300ff38')
assert 0xd4+struct.unpack('>h',guard[0xd4:0xd6])[0]==0x0c
assert b'4 PER PATTERN' in cf
data=assemble(STOCK.read_bytes(),cf,dsp)
ok,msg=safety.report(safety.preflight(load(STOCK.read_bytes()),data));print(msg)
assert ok and safety.VERSION=='1.11'
re=load(data).container
assert re.find(7).unpack()==dsp and re.find(3).unpack()==cf
for i in [2,4,5,8]:assert re.find(i)==prev.find(i)
file=p/'stage/DN2-HW149-OS1.11.syx'
file.write_bytes(data)
(p/'stage/SHA256SUMS').write_text(sha(data)+'  '+file.name+'\n')
print('HW149',sha(data),len(data))
