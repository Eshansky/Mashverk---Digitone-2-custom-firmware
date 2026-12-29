"""Consecutive notes on the same TRX-CP state, with changes to all eight knobs."""
from clap_audio import bench,T,K,np,render,metrics,out,json,cases,save
def pattern(seq,mask):
    b=bench.Bench(T.TRXCP)
    blocks=[]
    for i,(knobs,n) in enumerate(seq):
        p=b._prog()
        for k,v in enumerate(knobs):
            b.mem.put(b.L.state+4*(K.INP0+k),int(v)<<7)
        b.mem.put(b.L.state+4*K.VW['trg'],1)
        T.TRXCP.host(p,b.L)
        if i==0:T.TRXCP.init(p,b.L)
        T.TRXCP.trig(p,b.L)
        w=np.array([b.mem.get(b.L.state+4*j) for j in range(256)],dtype=np.uint32)
        x=np.empty(n*32,dtype=np.float32)
        render(w.ctypes.data,x.ctypes.data,n,mask)
        assert np.isfinite(x).all()
        for j,val in enumerate(w):b.mem.put(b.L.state+4*j,int(val))
        blocks.append(x.astype(float))
    return np.concatenate(blocks)
rng=np.random.default_rng(108)
seq=[]
for i in range(64):
    k=rng.integers(0,128,8).tolist()
    if i%4==0:k[4]=0
    seq.append((k,[172,86,43,86][i%4]))
a,b=[pattern(seq,m) for m in (0,11)]
score=metrics(a,b)
print(score)
(out/'repeat.json').write_text(json.dumps(score,indent=2))
assert score['snr']>60
for x in [a,b]:x[-441:]*=np.linspace(1,0,441)
save('Repeat-AB',np.concatenate([a,np.zeros(22050),b])*.78/max(abs(a).max(),abs(b).max()))
