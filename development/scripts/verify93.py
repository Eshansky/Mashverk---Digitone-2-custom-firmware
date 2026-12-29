"""Verify the actual SysEx. The only allowed HW92 delta is nine SHARC gain literals."""
import struct
from hashlib import sha256
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.image import bootstream
from dnfw.waverider import dsp
from build93 import BASE, BASE_SHA, CANDIDATE, OUT, CODE_SHA, SECTION_SHA

SHA='ea9bac36710caf68a5f05d36c3d947ede2bd749416530d88f7553507484e5c5a'
REFERENCE = Path('../backups/pre-hw93')
TRIAL = Path('../benchmarks/gain92')

def verify_delta(build):
    assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==BASE_SHA
    assert sha256(build.read_bytes()).hexdigest()==SHA
    before,after=[load(p.read_bytes()).container for p in (BASE,build)]
    for n in (2,3,4,5,8):
        assert before.find(n)==after.find(n), n
    old,new=[x.find(7).unpack() for x in (before,after)]
    assert old==(REFERENCE/'op4.bin').read_bytes()
    assert new==(OUT/'op4.bin').read_bytes()==(TRIAL/'final-section7.bin').read_bytes()
    assert sha256(new).hexdigest()==SECTION_SHA
    a,b=[(p/'op4-code.bin').read_bytes() for p in (REFERENCE,OUT)]
    assert len(a)==len(b)==70012 and b==(TRIAL/'final-code.bin').read_bytes()
    assert sha256(b).hexdigest()==CODE_SHA
    assert bootstream.read_span(old,dsp.PERC_L2_LOAD,len(a))==a
    expected=bytearray(old)
    bootstream.write_span(expected,dsp.PERC_L2_LOAD,b)
    assert new==expected
    # Match the complete boot map, including implicit zero runs and block boundaries.
    def layout(data):
        return [(h.target,h.count,h.has_payload,h.payload_at) for h in bootstream.walk(data).blocks]
    assert layout(old)==layout(new)
    assert sum(x!=y for x,y in zip(old,new))==sum(x!=y for x,y in zip(a,b))==27
    delta={4248:(.54,2),9169:(.54,2),10711:(.71,6),11741:(.36/127,3),
           11889:(.36/127,3),14280:(.52,3),16495:(.25,6),17022:(.25,6),18163:(.25,6)}
    left,right=[(p/'op4.asm').read_text().splitlines() for p in (REFERENCE,OUT)]
    assert len(left)==len(right)
    assert {i for i,(l,r) in enumerate(zip(left,right),1) if l!=r}==set(delta)
    for i,(value,db) in delta.items():
        for lines,x in [(left,value),(right,value*10**(db/20))]:
            assert lines[i-1].split(';')[0].strip()=='R12 = 0x'+struct.pack('>f',x).hex()
    print('HW93. PASS. All 9 gain constants match. 27 changed bytes in section 7. Boot map unchanged.')
    print('SHARC matches the tested ATLAS run byte-for-byte. All other sections equal HW92.')
if __name__=='__main__':
    verify_delta(CANDIDATE)
