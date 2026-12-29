"""Consecutive parameter changes, retriggers and reallocation of one voice."""
from drum_fast import OUT,build,json
from voice_fixture import runner,step,sharcldr,h,MD,poke,live,P
ref=(OUT/'clap/clap-section7.bin').read_bytes()
candidate=build(ref)
assert candidate==(OUT/'drum-fast-section7.bin').read_bytes()
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
pair=[runner(m,None,37,5,'PI-RS') for m in images]
rows=[]
for name in ['PI-RS','PI-SD','TRX-CY','PI-RS']:
    for i in range(10):
        params=list(live.defaults(name))
        if i>=2: params[1]=0.95
        if i>=4: params[0]=0.12
        if i>=6: params[2:]=[0.95,0.07,0.9,0.94,0.05,0.92]
        if i>=8: params=[0.99,0.01]*4
        h.mem.w.clear()
        h.set_controls(MD.ORDER.index(name),params)
        for r in pair:
            for k,v in h.mem.w.items(): poke(r.state,k,v)
            poke(r.state,P.NOTE_CELLS,live.bits(37. if i<6 else 82.))
        a,b=[step(r,i%2==0,{}) for r in pair]
        assert a[2]==b[2] and a[4]==b[4],(name,i)
        diff=[j for j,(x,y) in enumerate(zip(a[3],b[3])) if x!=y]
        assert all((32<=j<52 if name=='TRX-CY' else 20<=j<59) for j in diff),(name,i,diff)
        rows.append([name,i,a[0],b[0],sum(bool(x) for x in a[2])])
    print(rows[-10:],flush=True)
(OUT/'drum-changes.json').write_text(json.dumps(rows,indent=2))
