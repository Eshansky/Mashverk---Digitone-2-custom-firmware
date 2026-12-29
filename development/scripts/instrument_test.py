from voice_fixture import runner,step,MN,MD
from instrument_lab import build,OUT,json
import sharcldr,math,struct
ref=(OUT/'synth-section7.bin').read_bytes()
fast,meta=build(ref)
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,fast)]
old={k:v['original'] for k,v in meta['loops'].items()}
new={k:v['entry'] for k,v in meta['loops'].items()}
assert fast==(OUT/'instrument-section7.bin').read_bytes()
r=runner(images[1],MN.DEFAULTS['VO-6'],60,16)
for i in range(3):
    assert not any(step(r,i==0,new)[2])
print('Type 16 silent',flush=True)
rows={}
for name in [*MD.ORDER,*(n for n in MN.NAMES if n!='VO-6')]:
    typ=MN.TYPES[MN.NAMES.index(name)] if name in MN.NAMES else 5
    a,b=[runner(m,MN.DEFAULTS.get(name),60,typ,name if typ==5 else None) for m in images]
    peak=0; before=after=0; hits={}
    for i in range(5):
        x=step(a,i==0,old)
        y=step(b,i==0,new)
        assert x[2:]==y[2:],(name,i,[v==w for v,w in zip(x,y)])
        for k in old:
            assert x[1][k]==meta['loops'][k]['iterations']*y[1][k],(name,k,x[1],y[1])
            if y[1][k]: hits[k]=hits.get(k,0)+y[1][k]
        samples=struct.unpack('<32f',struct.pack('<32I',*x[2]))
        assert all(map(math.isfinite,samples))
        peak=max(peak,max(map(abs,samples)))
        before+=x[0];after+=y[0]
    rows[name]=dict(before=before,after=after,peak=peak,hits=hits)
    print(name,before,after,peak,hits,flush=True)
    (OUT/'instrument-all.json').write_text(json.dumps(rows,indent=2)+'\n')
