"""Experimental relocation of the stock DSP work area following the long FX lines."""
from drum_fast import OUT,dsp,bootstream,hashlib,jump
import struct
OLD=0x80459388
SIZE=0x8045a6c8-OLD
NEW=0x200ac908    # same modulo 128 as the old area
SITES=(0x1c168f,0x1c1bd5)
def build(image):
    if hashlib.sha256(image).hexdigest()!='0aea2e7c9e853c16a05b89622360a70b75270bfab60bee7fe10b6b3394294dcf':
        raise ValueError('Expected track-l2-section7.bin')
    assert NEW%128==OLD%128 and 0x200ac804<=NEW<NEW+SIZE<=dsp.PLATE_SAVE_L2
    assert all(b.target+b.count<=NEW or b.target>=NEW+SIZE for b in bootstream.walk(image).blocks)
    assert bootstream.read_span(image,OLD,SIZE)==bytes(SIZE)
    def load4(a):return struct.pack('<HHH',0xf04,a>>16,a&65535)
    assert image.count(load4(OLD))==2
    out=bytearray(bootstream.insert_before_final(image,dsp._blocks(NEW,bytes(SIZE))))
    for pc in SITES:
        a=dsp.sw_to_load(pc)
        assert bootstream.read_span(out,a,6)==load4(OLD)
        bootstream.write_span(out,a,load4(NEW))
    assert bootstream.read_span(out,NEW,SIZE)==bytes(SIZE)
    # The adjacent processor reads ten overlapping words after the call.
    # Mirror them before the original R1 load, which overwrites our temporary.
    site=0x1c1be8
    addr=dsp.sw_to_load(site)
    original=bootstream.read_span(out,addr,6)
    assert original==bytes.fromhex('011025006c7a')
    def transfer(op,a): return struct.pack('<HHH',op,a>>16,a&65535)
    code=b''.join(transfer(0x1001,NEW+i)+transfer(0x1101,OLD+i) for i in range(0,40,4))
    code+=original+jump(site+3)
    entry=0x200ac810
    assert 0x200ac804<=entry<entry+len(code)<=NEW
    assert all(b.target+b.count<=entry or b.target>=entry+len(code) for b in bootstream.walk(out).blocks)
    out=bytearray(bootstream.insert_before_final(out,dsp._blocks(entry,code)))
    bootstream.write_span(out,addr,jump(dsp.L2_SW+(entry-dsp.L2_LOAD)//2))
    assert bootstream.read_span(out,entry,len(code))==code
    return dsp._finish(out)
if __name__=='__main__':
    print(len(build((OUT/'track-l2-section7.bin').read_bytes())))
