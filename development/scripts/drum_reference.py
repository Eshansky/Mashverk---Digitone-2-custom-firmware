"""Measure full cumulative changes against the unpacked local LINK reference."""
from drum_fast import OUT,json,build,hashlib
from synth_lab import load,REFERENCE
from voice_fixture import runner,step,sharcldr
data=(OUT.parent/'builds/reference.syx').read_bytes()
assert hashlib.sha256(data).hexdigest()==REFERENCE
ref=load(data).container.find(7).unpack()
candidate=(OUT/'drum-fast-section7.bin').read_bytes()
assert candidate==build((OUT/'clap/clap-section7.bin').read_bytes())
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
results={}
for name in ['PI-RS','PI-SD','TRX-CY']:
    pair=[runner(m,None,60,5,name) for m in images]
    counts=[]
    for i in range(8):
        a,b=[step(r,i in (0,5),{}) for r in pair]
        assert a[2]==b[2] and a[4]==b[4],(name,i)
        counts.append([a[0],b[0]])
    results[name]=counts
    print(name,counts,flush=True)
(OUT/'drum-reference.json').write_text(json.dumps(results,indent=2))
