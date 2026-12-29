"""Reproduce the exact allowed HW93 -> HW94 image change."""
from build94 import BASE, BASE_SHA, CANDIDATE, OUT, CODE_SHA, sha256, load, expected, bs, dsp
SHA='496ebf6e571c2a79652cf57ed312010e15030671f46b027dc3406c4745369de1'
def verify_delta(build):
    assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==BASE_SHA
    assert sha256(build.read_bytes()).hexdigest()==SHA
    before,after=[load(p.read_bytes()).container for p in (BASE,build)]
    for n in (2,3,4,5,8):
        assert before.find(n)==after.find(n),n
    old,new=[x.find(7).unpack() for x in (before,after)]
    assert new==expected(old)==(OUT/'op4.bin').read_bytes()
    code=(OUT/'op4-code.bin').read_bytes()
    assert len(code)==70012 and sha256(code).hexdigest()==CODE_SHA
    for b in [old,new]:assert bs.read_span(b,dsp.PERC_L2_LOAD,len(code))==code
    def layout(b):
        return [(h.target,h.count,h.has_payload,h.payload_at) for h in bs.walk(b).blocks]
    assert layout(old)==layout(new)
    print('HW94 delta PASS. Two hook sites and trampoline tail only.',sum(a!=b for a,b in zip(old,new)),'changed bytes. Boot map, synth code and CF unchanged.')
if __name__=='__main__':verify_delta(CANDIDATE)
