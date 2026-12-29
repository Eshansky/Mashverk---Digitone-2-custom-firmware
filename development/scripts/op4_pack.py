from op4_cf import build,out,Path,load
from dnfw.mods import waverider as W
from dnfw.osport.port import assemble
import hashlib
from dnfw.mods import platform, inkey, midiarp
from dnfw.waverider import coldfire
b=build()
# No ColdFire table transmission.
chunks=W._chunks
def synth_chunks():
 from dnfw.sampler import machines as sm
 return [c for c in chunks() if c[0]!=sm.TABLE_LOAD]
W._chunks=synth_chunks
W.SPEC=dict(W.SPEC,edits=[e.to_json() for e in b['edits']],layout=b['layout'], **{k:dict(load=b[k]['load'],code=b[k]['code'].hex()) for k in ('chunk','c_chunk','machines_chunk')})
stock=Path('../firmware/cache/dn2.syx').read_bytes()
# Start with stock intro and stock transpose. Keep the independent ARP OFS IN SCALE.
main,others=platform.split(load(stock).container.find(3).unpack())
base=bytearray(W._main_os(main))
from dnfw.mods import arpmodes
for e in arpmodes.SPEC['guards']+arpmodes.SPEC['edits']:
 at=e['va']-W.BASE
 expected=bytes.fromhex(e.get('stock',e.get('bytes')))
 assert base[at:at+len(expected)]==expected,e['what']
for e in arpmodes.SPEC['edits']:
 at=e['va']-W.BASE
 new=bytes.fromhex(e['new'])
 base[at:at+len(new)]=new
midiarp.check(bytes(base))
midiarp.write(base,main)
inkey.check(bytes(base))
arp=inkey.SPECS['arpscale']
for edit in arp['edits']:
 at=edit['va']-W.BASE
 new=bytes.fromhex(edit['new'])
 base[at:at+len(new)]=new
chunks13=[(addr,code) for addr,code,_ in synth_chunks()]+[(arp['code']['va'],bytes.fromhex(arp['code']['blob']))]
import lpg_cf
import diff54_cf
import control72
import mod22
linked={}
others+=mod22.install(base,linked=linked)
chunks13.append(control72.install(base,diff54_cf.install(base,lpg_cf.install(base),linked=linked),b))
payloads={3:platform.join(bytes(base),others+[(platform.area.CODE,platform.area.CodeChunk(a,x).pack()) for a,x in chunks13])}
sec=(out/'op4.bin').read_bytes()
data=assemble(stock,payloads[3],sec)
fw=load(data)
assert fw.container.find(3).unpack()==payloads[3] and fw.container.find(7).unpack()==sec
print(len(data),hashlib.sha256(data).hexdigest())
Path('../builds/OP4-HW92-candidate.syx').write_bytes(data)
