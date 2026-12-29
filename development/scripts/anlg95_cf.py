"""One real SYN record for WaveTone. Do not overload MAST, FINE or DRIF."""
import struct
ENTRY=349
SLOT=64
def append_record(r,label):
    # Terminal +8 format words belong to the preceding record.
    tail=r[348*60+8:]
    del r[348*60+8:]
    names=b'Analog Character\0ANLG\0'
    name=label+8+len(tail)
    p=348*60
    r+=r[251*60+8:252*60+8] # copy DRIF's native 7-bit knob and formatter
    for ofs,n in [(12,SLOT),(24,0),(32,0xffffffff),(36,0xffffffff),(40,0xffffffff),
                  (48,name),(56,name+17)]:
        struct.pack_into('>I',r,p+ofs,n)
    assert len(r)==349*60+8 and r[p+8:p+12]==bytes.fromhex('00000001')
    r+=tail+names
    assert len(r)%2==0

def panel(main,b):
    # The boot constructor emits the eight slot IDs to stack, separately
    # from the MIDI lookup at 0x401f7984. Keep that lookup unchanged.
    ctor=0x400caace-0x40000400
    old=bytes.fromhex(
        '42af00a4 203c000000f6 223c000000f7 2f40008c 2f410090 '
        '103cfff8 123cfff9 2f400094 2f410098 103cfffa 123cfffb '
        '2f40009c 2f4100a0 103cfffc 123c000a 2f4000a8 2f4100ac')
    assert main[ctor:ctor+len(old)]==old and len(old)==72
    # Same argument block, D0=252 D1=10 and same last MOVE flags.
    new=struct.pack('>HIHHHI',0x203c,ENTRY,0x2f40,164,0x203c,246)
    for n in range(6):
        new+=struct.pack('>HHH',0x2f40,140+n*4,0x5280)
    new+=bytes.fromhex('720a 4e71 4e71 4e71 4e71 4e71 2f4000a8 2f4100ac')
    assert len(new)==len(old)
    main[ctor:ctor+len(old)]=new
    # The slot table at startup must remain bounded to the 320 stock IDs.
    # Do a direct reverse lookup here, for machine 1 only.
    from dnfw.waverider import coldfire as cf
    from dnfw.patch.assemble import assemble
    a=cf.SLOT_HOOK-cf.BASE
    orig=b['layout']['slot_shim']
    assert main[a:a+6]==struct.pack('>HI',0x4ef9,orig)
    blob=b['machines_chunk']
    at=blob['load']+len(blob['code'])
    payload=assemble(f""".text
 move.l %a0,%d0
 cmpi.l #{SLOT},%d0
 bne.s 1f
 move.l %sp@(12),%d0
 cmpi.l #1,%d0
 bne.s 1f
 move.l #{ENTRY},%d0
 jmp 0x400dc0ac
1: jmp {orig:#x}
""",base=at)
    assert at+len(payload)<=cf.MCHUNK_END
    blob['code']+=payload
    struct.pack_into('>I',main,a+2,at)
