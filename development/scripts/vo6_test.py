"""VO-6 differential tests on consecutive isolated blocks with fresh inputs per case."""
from pathlib import Path
import math, json, struct
from synth_lab import OUT, dsp, sharcldr, sharc_run
from vo6_lab import optimize, LOOPS, DPRO
import sys
extended = "--dpro" in sys.argv
loops = LOOPS | (DPRO if extended else {})
from voice_fixture import runner,step,MN
typ=16
ref=(OUT/'synth-section7.bin').read_bytes()
fast,info=optimize(ref,extended)
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,fast)]

cases=[('default',60,MN.DEFAULTS['VO-6']),('low',36,[15,95,0,127,0,20,70,64]),
       ('high',84,[118,8,90,90,100,80,100,64]),('mixed',55,[80,45,127,48,0,30,127,64])]
if extended:
    cases=[(name,60,MN.DEFAULTS[name]) for name in ('DPRO-DDRW','DPRO-DENS','VO-6')]
results={}
for name,note,knobs in cases:
    if extended:
        typ=MN.TYPES[list(MN.NAMES).index(name)]
    a,b=[runner(mem,knobs,note,typ) for mem in images]
    rows=[]
    peak=0
    for i in range(8):
        x=step(a,i in (0,5),loops)
        y=step(b,i in (0,5),{k:int(v['pc'],16) for k,v in info.items()})
        assert x[2:]==y[2:],(name,i,x[:2],y[:2],[u==v for u,v in zip(x,y)])
        assert all(x[1][k]==(37 if k=="dens_wave" else 16)*y[1][k] for k in loops)
        samples=struct.unpack('<32f',struct.pack('<32I',*x[2]))
        assert all(map(math.isfinite,samples))
        peak=max(peak,max(map(abs,samples)))
        rows.append(dict(before=x[0],after=y[0],saved=x[0]-y[0],iterations=x[1]))
    assert peak>0 and sum(row['saved'] for row in rows)>0
    results[name]=dict(note=note,knobs=knobs,peak=peak,blocks=rows)
    print(name,peak,[row['saved'] for row in rows],flush=True)
(OUT/('dpro-cases.json' if extended else 'vo6-cases.json')).write_text(json.dumps(results,indent=2)+'\n')
