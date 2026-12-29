from pathlib import Path
from dnfw.osport.port import assemble
from dnfw.mods import platform
from dnfw.firmware.load import load
from dnfw import safety
from build94 import STOCK
import json,hashlib,struct
p=Path(__file__).resolve().parent
old=Path('../builds/HW112/DN2-HW112-OS1.11.syx').read_bytes()
sha=lambda x:hashlib.sha256(x).hexdigest()
assert __debug__ and sha(old)=='6d7f8b84da4ee48596e0a3e7f4e758e08ce0ffa81b7b1bdca639bd29737f6068'
prev=load(old).container
sy={l.split()[2]:int(l.split()[0],16)for l in (p/'symbols').read_text().splitlines() if len(l.split())==3}
ui=json.loads((p/'cf/hw41/symbols.json').read_text())
cf=(p/'cf/source.bin').read_bytes()
main,parts=platform.split(cf)
be=lambda v:struct.pack('>I',v)
assert len(parts)==8
# Only the receiver's absolute JSR to the UI needs relocation.
code=(p.parent/'twin112-final/twin.bin').read_bytes()
oldpoll=0x46ac357c
off=0x468613e4-sy['twin_tdm']
assert code.count(be(oldpoll))==1 and code[off-2:off+4]==bytes.fromhex('4eb9')+be(oldpoll)
assert 0x46ac0000<=ui['wr_poll']<0x46ad0000 and not ui['wr_poll']%2
code=code[:off]+be(ui['wr_poll'])+code[off+4:]
(p/'twin.bin').write_bytes(code)
(p/'device.inc').write_text((p.parent/'twin112-final/device.inc').read_text().replace(hex(oldpoll),hex(ui['wr_poll'])))
assert sy['twin_tdm']==0x46860000 and sy['twin_tdm']+len(code)==sy['_data_end'] and sy['_end']<0x468f0000
assert code.count(be(0x4012c780))==1 and not any(be(t) in code for t in [0x4012c4b2,0x4012c360])
assert be(ui['wr_poll']) in code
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
cf=platform.join(bytes(patch),parts)
dsp=(p/'final7.bin').read_bytes()
(p/'cf/cf.bin').write_bytes(cf)
(p/'symbols.json').write_text(json.dumps(sy,indent=2))
for d in ('stage','sections107'):(p/d).mkdir(exist_ok=True)
(p/'sections107/section_7_BLOB.bin').write_bytes(dsp)
assert len(dsp)<1048576
prior={z.load:z for t,v in platform.split(prev.find(3).unpack())[1] for z in [platform.area.CodeChunk.unpack(v)]}
assert code[:off]+be(oldpoll)+code[off+4:]==prior[sy['twin_tdm']].image
assert be(ui['wr_poll']) in code
print('HW121, TWIN UI callback at',hex(ui['wr_poll']))
assert dsp==(p.parent/'guard118/final7.bin').read_bytes()
previous=load(Path('../builds/HW120a/DN2-HW120a-OS1.11.syx').read_bytes()).container
prev_cf=previous.find(3).unpack()
oldtable=json.loads((p.parent/'ui120a/cf/hw41/symbols.json').read_text())['gr_weight']
def read_costs(img,adr):
 z,=[i for t,area in platform.split(img)[1] for i in (platform.area.CodeChunk.unpack(area),) if i.load<=adr< i.load+len(i.image)]
 return z.image[adr-z.load:adr-z.load+72]
assert read_costs(cf,ui['gr_weight'])==read_costs(prev_cf,oldtable)
assert bytes.fromhex('0c8000055f006394') in cf
print('All fixed weights and budget verified')
data=assemble(STOCK.read_bytes(),cf,dsp)
ok,msg=safety.report(safety.preflight(load(STOCK.read_bytes()),data));print(msg)
assert ok and safety.VERSION=='1.11'
re=load(data).container
assert re.find(3).unpack()==cf and re.find(7).unpack()==dsp
for k in (5,2,4,8,7):assert re.find(k)==previous.find(k)
f=p/'stage/DN2-HW121-OS1.11.syx'
f.write_bytes(data);(f.parent/'SHA256SUMS').write_text(sha(data)+'  '+f.name+'\n')
print('HW121',len(data),sha(data))
