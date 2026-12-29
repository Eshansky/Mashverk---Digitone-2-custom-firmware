"""Publish the offline candidate only after paired emulator checks."""
from fx_l2 import OUT,build,hashlib
import json
result={}
for kind in ['midi','sid','mixed']:
    a,b=[json.loads((OUT/f'fx-check-{kind}-{i}.json').read_text()) for i in [0,1]]
    assert len(a)==len(b)==(3 if kind=='midi' else 4)
    rows=[]
    for x,y in zip(a,b):
        assert x['samples']==y['samples'] and y['old']==20
        assert all(isinstance(s,int) for buf in x['samples'].values() for s in buf)
        delta=x['DDR']-y['DDR']
        added=y['L2']-x['L2']
        extra=y['n']-x['n']
        assert delta==x['old']-20 and added==delta+20 and extra==22
        invalid={k:sum((s&0x7f800000)==0x7f800000 for s in buf) for k,buf in x['samples'].items()}
        rows.append(dict(extra_instructions=extra,DDR=[x['DDR'],y['DDR']],L2=[x['L2'],y['L2']],
                         nonfinite_bit_patterns=invalid,estimated_points=round(100*(.9*(10*delta-4*added)-extra)/666667,3)))
    result[kind]=rows
    print(kind,[(r['DDR'],r['estimated_points']) for r in rows])
data=build((OUT/'track-l2-section7.bin').read_bytes())
result['sha256']=hashlib.sha256(data).hexdigest()
print(result['sha256'])
(OUT/'fx-l2.json').write_text(json.dumps(result,indent=2))
(OUT/'fx-l2-section7.bin').write_bytes(data)
