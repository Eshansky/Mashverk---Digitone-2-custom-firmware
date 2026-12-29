"""Fresh boots from the released SysEx. Do not inject any FX calls during boot."""
from pathlib import Path
import sys, hashlib, json, time
import emu_boot_check as b
from dnfw.firmware.load import load
from unicorn import UC_HOOK_CODE
from unicorn.m68k_const import UC_M68K_REG_PC, UC_M68K_REG_A7
from dnfw.mods import platform
out=Path(__file__).parent
version, seed = sys.argv[1:3]
package=Path(f'../builds/HW{version}/DN2-HW{version}-OS1.11.syx') if version!='stock' else Path('../firmware/Digitone_II_OS1.11.syx')
if version=='149':package=out/'stage'/package.name
sha=hashlib.sha256(package.read_bytes()).hexdigest()
if version!='stock':
    assert sha==(package.parent/'SHA256SUMS').read_text().split()[0]
main=load(package.read_bytes()).container.find(3).unpack()
env_path=out.parent/('mashverk149/cf' if version not in ('94','stock') else '')/'hw41'/'env.json'
env=json.loads(env_path.read_text())
if version=='149':fw146=package.read_bytes();table146=json.loads((out/'cf/hw41/symbols.json').read_text())['gr_weight']
at=b.found(b.symbols.resolve(main).panel_diff,main)
print(version,sha,'seed',seed,'panel',hex(at),flush=True)
watch={'panel':at,'ctor':0x400caace,'frame':0x400274ba,'fx':0x400275ca,'resume':0x400275d2,'copy':0x400275de,'reporter':b.REPORTER,'photo':0x00180000}
if version!='stock':
    watch.update(transport=env['transport77'],env_tick=env['env_tick'],lfo4=env['lfo4_init'])
hits={k:0 for k in watch}
def pre(m):
    if seed!='zero': b.poison_ram(m,int(seed))
    for name,addr in watch.items():
        def hit(uc,a,size,data,k=name):
            hits[k]+=1
            if k in ('reporter','photo'):uc.emu_stop()
        m.uc.hook_add(UC_HOOK_CODE,hit,begin=addr,end=addr)
start=time.monotonic()
limit=int(sys.argv[3]) if len(sys.argv)>3 else 1200000000
m,st,stop=b.quickboot.run(str(package.resolve()),main,limit=limit,pre_start=pre)
print('stop',stop,'n',st['n'],'pc',hex(m.uc.reg_read(UC_M68K_REG_PC)),'sp',hex(m.uc.reg_read(UC_M68K_REG_A7)),'sec',round(time.monotonic()-start,2))
print(hits,'tasks',len(st['task_create_hits']),'sem kicks',st['sem_kicks'],'depack clamps',st['depack_clamps'])
assert stop=='instruction limit' and st['n']==limit and hits['panel'] and not hits['reporter'] and not hits['photo']
if version!='stock':
    _,chunks=platform.split(main)
    code=[platform.area.CodeChunk.unpack(v) for tag,v in chunks if tag==platform.area.CODE]
    def expected(pc,n):
        x=next(c for c in code if c.load<=pc<c.load+len(c.image))
        return x.image[pc-x.load:pc-x.load+n]
    def rd(pc,n=4):return int.from_bytes(m.uc.mem_read(pc,n),'big')
    hook=rd(0x400275cc)
    assert bytes(m.uc.mem_read(hook,32))==expected(hook,32)
    assert bytes(m.uc.mem_read(env['transport77'],64))==expected(env['transport77'],64)
    target=rd(hook+12)
    print('loaded FX target',hex(target),'expected',hex(env['transport77']))
    assert (version=='95') == (target!=env['transport77'])
    import json as js
    names=js.loads((out/'symbols.json').read_text())
    assert rd(0x4012095c)==names['twin_entry']
    assert bytes(m.uc.mem_read(0x46860000,names['_data_end']-0x46860000))==(out/'twin.bin').read_bytes()
    assert not any(m.uc.mem_read(names['_data_end'],names['_end']-names['_data_end']))
    table=js.loads((out.parent/'mashverk149/cf/hw41/symbols.json').read_text())['gr_weight']
    if version=='149':assert table146==table and package.read_bytes()==fw146
    assert bytes(m.uc.mem_read(table,88))==expected(table,88)
    assert (rd(table+64),rd(table+68))==(8519,7500)
    from settings135 import fixed135
    for t,v in fixed135.items():assert rd(table+4*t)==v
    print(fixed135)
    print('ColdFire table verified',rd(table+64),rd(table+68))
    print('TWIN installed, cold BSS empty')
    if version=='149' and seed=='zero':
        folder=out/'fresh'
        folder.mkdir(exist_ok=True)
        for addr,n in [(0x42430000,65536),(0x44640000,262146),(0x44500000,131072),(0x40290000,65536),(0x42c60000,65536)]:
            (folder/('%08x.bin'%addr)).write_bytes(m.uc.mem_read(addr,n))
assert len(st['task_create_hits'])==8 and not st['depack_clamps']
print('UI boot PASS')
if seed=='zero':
    from emu import snapshot
    print('snapshot', snapshot.save(m,str(out/(version+'.snap'))))
