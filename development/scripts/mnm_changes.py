"""Consecutive knob changes and retriggers, with reassignment of a voice."""
from voice_fixture import runner,step,MN,sharcldr,h,poke,P,live
from digi_fast import OUT,json,build
from fm_fast import build as fm_build
ref=(OUT/'mnm-fast-section7.bin').read_bytes()
candidate=build(fm_build(ref))
assert candidate==(OUT/'digi-fast-section7.bin').read_bytes()
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
names=['FM+PAR','DPRO-DDRW','FM+STAT','DPRO-DENS','FM+DYN','FM+PAR']
def machine(n): return MN.TYPES[list(MN.NAMES).index(n)]
pair=[runner(m,MN.DEFAULTS[names[0]],60,machine(names[0])) for m in images]
rows=[]
for name in names:
    for i,knobs in enumerate([MN.DEFAULTS[name],[127]*8,[0,127]*4,[127,0]*4,[0]*8,[64]*8]):
        h.mem.w.clear()
        h.set_mnm(machine(name),knobs)
        for r in pair:
            for k,v in h.mem.w.items(): poke(r.state,k,v)
            poke(r.state,P.NOTE_CELLS,live.bits(float(40+9*i)))
        a,b=[step(r,i%2==0,{}) for r in pair]
        assert a[2:]==b[2:],(name,i,[j for j,(x,y) in enumerate(zip(a[3],b[3])) if x!=y])
        rows.append([name,i,a[0],b[0],sum(bool(x) for x in a[2])])
    print(rows[-6:],flush=True)
(OUT/'mnm-changes.json').write_text(json.dumps(rows,indent=2))
