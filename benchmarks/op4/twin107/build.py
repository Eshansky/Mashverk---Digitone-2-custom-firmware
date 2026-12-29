"""Build a RAM-only test variant from the exact HW105 release."""
import struct,hashlib,json,os
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.mods import platform
from dnfw import safety
from dnfw.osport.port import assemble
from build94 import STOCK
root=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def build():
    original=Path('../builds/HW105/DN2-HW105-OS1.11.syx').read_bytes()
    assert sha(original)=='db575eedb26253135c12bc971fad1bcea1b107bb695cc1614520419f4daf6165'
    old=load(original).container
    src=(root/'cf/source.bin').read_bytes()
    main,parts=platform.split(src)
    assert len(parts)==8 and platform.join(main,parts)==src
    assert all(tag==platform.area.CODE for tag,_ in parts)
    dis=(root/'twin.dis').read_text()
    syms={s.split()[2]:int(s.split()[0],16) for s in (root/'symbols').read_text().splitlines() if len(s.split())==3}
    code=(root/'twin.bin').read_bytes()
    base=0x46860000
    end=syms['_end']
    assert base+len(code)==syms['_data_end'] and end<=0x468f0000
    reserved=[(0x47080000,0x47c80000),(base,end)]
    for tag,v in parts:
        c=platform.area.CodeChunk.unpack(v)
        assert all(c.load+len(c.image)+c.bss<=lo or c.load>=hi for lo,hi in reserved)
    def read(a,n):return main[a-platform.BASE:a-platform.BASE+n]
    assert read(0x4012095a,6)==bytes.fromhex('4ef940126a0c')
    assert read(0x4012092c,18)==bytes.fromhex('2f027402222f0008206f000c202f0010b480')
    assert read(0x4012169a,6)==bytes.fromhex('47f940207ae6')
    assert read(0x4012c59a,12)==bytes.fromhex('4fefffec48d7043c282f0018')
    for a in (0x4012c780,0x4012c4b2,0x4012c360):
        assert struct.pack('>I',a) not in code and hex(a)[2:] not in dis
    assert '4012c59a' in dis and '401233f2' in dis
    idx=0x4012095c-platform.BASE
    patched=bytearray(main)
    patched[idx:idx+4]=struct.pack('>I',syms['twin_entry'])
    ext=platform.area.CodeChunk(base,code,end-syms['_data_end'])
    cf=platform.join(bytes(patched),parts+[(platform.area.CODE,ext.pack())])
    (root/'cf/cf.bin').write_bytes(cf)
    dsp=(root/'cf/op4.bin').read_bytes()
    (root/'cf/op4.bin').write_bytes(dsp)
    raw=assemble(STOCK.read_bytes(),cf,dsp)
    ok,msg=safety.report(safety.preflight(load(STOCK.read_bytes()),raw))
    print(msg)
    assert ok and safety.VERSION=='1.11'
    new=load(raw).container
    assert new.find(3).unpack()==cf
    for i in [5,2,4,8]:assert new.find(i)==old.find(i),i
    a,parts2=platform.split(new.find(3).unpack())
    assert a==patched and parts2[:-1]==parts
    print('HW107 RAM-only, unchanged HW105 bootstrap, updater, metadata, Outbox. New CF chunk',len(code),'+',ext.bss,'BSS')
    print('Main delta',[(hex(i+platform.BASE),u,w) for i,(u,w) in enumerate(zip(main,a)) if u!=w])
    f=root/'stage/DN2-HW107-OS1.11.syx'
    f.write_bytes(raw);(root/'stage/SHA256SUMS').write_text(sha(raw)+'  '+f.name+'\n')
    print(f.name,len(raw),sha(raw))
    (root/'sections107').mkdir(exist_ok=True)
    (root/'sections107/section_7_BLOB.bin').write_bytes(dsp)
    (root/'symbols.json').write_text(json.dumps(syms,indent=2))
if __name__=='__main__':build()
