from pathlib import Path
import json
out=Path('../benchmarks')
result={}
for kind in ['midi','mixed','sid']:
    a,b=[json.loads((out/f'checked-{kind}-{i}.json').read_text()) for i in [0,1]]
    assert len(a)==len(b)==(3 if kind=='midi' else 4)
    rows=[]
    for x,y in zip(a,b):
        assert x['samples']==y['samples'] and y['old']==0 and x['n']==y['n']
        assert x['DDR']-y['DDR']==y['L2']-x['L2']==x['old']
        assert all(isinstance(s,int) for buf in x['samples'].values() for s in buf)
        invalid={k:sum((s&0x7f800000)==0x7f800000 for s in buf) for k,buf in x['samples'].items()}
        rows.append(dict(instructions=x['n'],DDR=[x['DDR'],y['DDR']],L2=[x['L2'],y['L2']],moved=x['old'],
                         nonfinite=invalid,estimated_points=round(100*5.4*x['old']/666667,3)))
    result[kind]=rows
    print(kind,rows)
(out/'track-l2.json').write_text(json.dumps(result,indent=2))
