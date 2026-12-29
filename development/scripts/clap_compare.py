"""One-second native-rate comparisons, plus longer listening examples."""
from clap_audio import audio,init,metrics,cases,out,save,np,json
rng=np.random.default_rng(109)
tests=dict(cases)
for i in range(160):
    k=rng.integers(0,128,8) if i<128 else rng.choice([0,127],8)
    if i%2==0:k[4]=0
    tests[f'check{i}']=k.tolist()
rows={}
for name,k in tests.items():
    w=init(k)
    x=audio(w,0); y=audio(w,11)
    r=metrics(x,y)
    r['tail_dbfs']=float(10*np.log10(1e-24+np.mean(x[4410:]**2)))
    rows[name]=dict(knobs=k,**r)
(out/'compare.json').write_text(json.dumps(rows,indent=2))
for k in ['level','attack','tail','band','snr','peak']:
    options=[(abs(r[k]),n) for n,r in rows.items() if k!='tail' or r['tail_dbfs']>-70]
    print(k,min(options) if k=='snr' else max(options))
print('min snr',min((r['snr'],n) for n,r in rows.items()))
print('low snr',[(n,round(r['snr'],1)) for n,r in rows.items() if r['snr']<60][:15])
order=['Default','Rate0','Room','Hard','Dry','Soft']
pairs=[]
for name in order:
    w=init(cases[name])
    pair=[audio(w,m,2068)[:66150] for m in (0,11)]
    for x in pair:x[-441:]*=np.linspace(1,0,441)
    pairs.append(pair)
gain=0.78/max(abs(x).max() for pair in pairs for x in pair)
for label,seq in [('A',[p[0] for p in pairs]),('B',[p[1] for p in pairs]),('AB',sum(pairs,[]))]:
    save(label,gain*np.concatenate(seq))
