"""Signal tests at the machine's native sample rate, before the DN2 mixer."""
from pathlib import Path
import ctypes as C, wave,json
import numpy as np
from dnfw.md import bench,core as K,trx2 as T,machines
out=Path('../benchmarks/clap')
render=C.CDLL(str(out/'model.dylib')).render
render.argtypes=[C.c_void_p,C.c_void_p,C.c_int,C.c_int]
render.restype=None
cases={'Default':machines.DEFAULTS['TRX-CP'],'Rate0':(64,64,127,64,0,32,32,64),
       'Dry':(105,96,98,27,42,0,0,30),'Room':(24,22,32,30,110,120,110,40),
       'Hard':(127,0,127,127,0,127,127,127),'Soft':(32,100,0,68,33,45,95,24)}
def init(knobs):
    b=bench.Bench(T.TRXCP)
    p=b._prog()
    for k,v in enumerate(knobs):b.mem.put(b.L.state+4*(K.INP0+k),int(v)<<7)
    b.mem.put(b.L.state+4*K.VW['trg'],1)
    T.TRXCP.host(p,b.L); T.TRXCP.init(p,b.L); T.TRXCP.trig(p,b.L)
    return np.array([b.mem.get(b.L.state+4*i) for i in range(256)],dtype=np.uint32)

def audio(w,mask,n=1379):
    buf=w.copy()
    x=np.empty(n*32,dtype=np.float32)
    render(buf.ctypes.data,x.ctypes.data,n,mask)
    assert np.isfinite(x).all()
    return x.astype(float)

def check(knobs,x):
    b=bench.Bench(T.TRXCP)
    expected=np.concatenate([b.block([v<<7 for v in knobs],True)]+[b.block() for _ in range(15)])
    assert np.array_equal(x[:len(expected)],expected), (knobs,np.max(abs(x[:len(expected)]-expected)))

def metrics(a,b):
    def db(x):return 10*np.log10(x+1e-24)
    def level(x):return db(np.mean(x*x))
    def diff(x,y):return float(level(y)-level(x))
    f=np.fft.rfftfreq(len(a),1/44100)
    edges=[30,60,120,240,480,960,1920,3840,7680,15360,22051]
    def bands(x):
        power=abs(np.fft.rfft(x))**2
        return db(np.histogram(f,edges,weights=power)[0]/len(x)**2)
    s,t=bands(a),bands(b)
    active=np.maximum(s,t)>max(s.max(),t.max())-40
    return dict(level=diff(a,b),attack=diff(a[:1323],b[:1323]),tail=diff(a[4410:],b[4410:]),
                band=float(max(abs(t[active]-s[active]))),snr=float(level(a)-level(a-b)),
                peak=float(20*np.log10(max(abs(b))/max(abs(a)))))
def save(name,x):
    with wave.open(str(out/(name+'.wav')),'wb') as w:
        w.setparams((1,2,44100,0,'NONE',''))
        w.writeframes(np.rint(x*32767).astype('<i2').tobytes())

if __name__=='__main__':
    data={}
    for name,k in cases.items():
        w=init(k); a=audio(w,0)
        check(k,a)
        data[name]={m:metrics(a,audio(w,m)) for m in (31,27,11,9,1,3,7,8)}
        print(name,[(m,round(v['snr'],1),round(v['band'],2)) for m,v in data[name].items()],flush=True)
    (out/'screen.json').write_text(json.dumps(data,indent=2))
