"""Stress test frames taken before the last tasks came online, SR 2704."""
import candidate115 as pkg, hashlib
from ab115 import new114, new115, capture,verify
import bridge as tb
from dnfw.perc import guard as G
p=pkg.p
assert hashlib.sha256(pkg.syx.read_bytes()).hexdigest() in (p/'early.log').read_text()
raw=(p/'early-frames.bin').read_bytes()
assert hashlib.sha256(raw).hexdigest() in (p/'early.log').read_text()
assert len(raw)==128*2688
a,b=new114(),new115()
x,y=capture(a),capture(b)
peak=0.
for j in range(128):
    packet=tb.sf.swap16(raw[2688*j:2688*(j+1)])
    assert packet[:2]==b'\x03\x00'
    for sh in a,b:
        sh.block(packet)
        assert not sh.s.pcstk and not sh.s.loopstk and not sh.s.mem.r(G.SKIPMASK)
    pkg.check(b.s.mem,post=True)
    main,tr=verify(a,b,x,y)
    peak=max(peak,float(abs(main).max()))
print('Forced early interrupt packets 128/128 processed on HW114 and HW115, identical outputs, peak',peak,'PASS')
