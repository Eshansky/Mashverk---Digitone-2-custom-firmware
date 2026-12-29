"""Measure full cumulative changes against the unpacked local LINK reference."""
from drum_fast import OUT,json,build,hashlib
from synth_lab import load,REFERENCE
from voice_fixture import runner,step,sharcldr
data=(OUT.parent/'builds/reference.syx').read_bytes()
assert hashlib.sha256(data).hexdigest()==REFERENCE
ref=load(data).container.find(7).unpack()
candidate=(OUT/'digi-fast-section7.bin').read_bytes()
from voice_fixture import MN
assert hashlib.sha256(candidate).hexdigest()=='384e8eeff5d952ad21a34497e6624e348cf12e3eaa93e77e95d4f7976d5878de'
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
results={}
for name in [n for n in MN.NAMES if n!='VO-6']:
    pair=[runner(m,MN.DEFAULTS[name],60,MN.TYPES[list(MN.NAMES).index(name)]) for m in images]
    counts=[]
    for i in range(8):
        a,b=[step(r,i in (0,5),{}) for r in pair]
        assert a[2]==b[2] and a[4]==b[4],(name,i)
        counts.append([a[0],b[0]])
    results[name]=counts
    print(name,counts,flush=True)
(OUT/'mnm-total.json').write_text(json.dumps(results,indent=2))
