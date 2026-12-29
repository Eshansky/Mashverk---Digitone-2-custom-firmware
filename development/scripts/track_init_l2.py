"""Offline-only boot stream. Relocate the 16 mono blocks before the second pointer table is copied."""
from drum_fast import OUT,dsp,bootstream,jump,hashlib,json
import struct
L2=0x200ac000
TABLE=0x254a60
SITE=0x1c14db
def build(ref):
    if hashlib.sha256(ref).hexdigest()!='384e8eeff5d952ad21a34497e6624e348cf12e3eaa93e77e95d4f7976d5878de':
        raise ValueError('Expected digi-fast-section7.bin')
    length=2048+4
    assert dsp.PLATE_L2_LOAD+len(dsp.objects()['plate'])+256<=L2<L2+length<=dsp.PLATE_SAVE_L2
    assert all(b.target+b.count<=L2 or b.target>=L2+length for b in bootstream.walk(ref).blocks)
    slot=json.loads((OUT/'instrument.json').read_text())['loops']['ddrw_mix']
    entry=slot['entry']
    assert entry==12511065 and slot['size']==296
    assert bootstream.read_span(ref,dsp.l2_sw_to_load(slot['original']-5),6)!=jump(entry)
    assert jump(entry) not in ref
    original=bootstream.read_span(ref,dsp.sw_to_load(SITE),6)
    assert original==bytes.fromhex('140f2500604a')
    def word(op,x): return struct.pack('<HHH',op,x>>16,x&65535)
    code=word(0x1100,L2+2048)
    for t in range(16):
        code+=word(0xf00,L2+128*t)+word(0x1100,TABLE+4*t)
    code+=word(0x1000,L2+2048)+original+jump(SITE+3)
    assert len(code)<=slot['size']
    out=bytearray(bootstream.insert_before_final(ref,dsp._blocks(L2,bytes(length))))
    bootstream.write_span(out,dsp.sw_to_load(SITE),jump(entry))
    bootstream.write_span(out,dsp.l2_sw_to_load(entry),code)
    assert bootstream.read_span(out,L2,length)==bytes(length)
    return dsp._finish(out)
if __name__=='__main__':
    from synth_lab import sharcldr,sharc_run
    import sharc_dn2_fixups as fx
    from sharc_waverider_voice import poke,word
    fx.bind('../emulator/digikit-6f812e9/tools')
    ref=(OUT/'digi-fast-section7.bin').read_bytes()
    candidate=build(ref)
    for image,base in [(ref,0x804acf90),(candidate,L2)]:
        r=sharc_run.Runner(sharcldr.LoadedMemory.from_stream(image),0x1c14b2,regs={'M6':1,'M14':1,'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
        for t in range(16):poke(r.state,TABLE+4*t,0x804acf90+128*t)
        status,pc,n=fx.run(r,1500,fx.Fixups(),list(range(0x1c1585,0x1c1589)))
        print(status,pc,n)
        for t in range(16):
            assert word(r.state,TABLE+4*t)==base+t*128
            a=0x257ea8+(t//2)*16+4*(t%2)
            assert word(r.state,a)==base+t*128,(t,word(r.state,a))
        assert status=='stop'
    (OUT/'track-l2-section7.bin').write_bytes(candidate)
