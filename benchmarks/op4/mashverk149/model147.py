"""HW147. Synthetic block device with strict access ranges and a trace of every call.
Test code receives a prepared MIDI stream only. Never imports a host MIDI client."""
from paths129 import *
T=0x5dc000
def mark(i):return T+(i+1)*1024-1
def tag(i):
    r=be(0x54574431,i,0xffffffff-i)
    return (r+be(zlib.crc32(r))).ljust(512,b'\0')
def tst(g):return struct.unpack('>11I',g.ask(124,b'TWIN109?')[9:])
def states(g):return tst(g)[:3],g.status()[:2],g.status()[5]
def traced(g):return g.rd(g.symbols['checked147'])
class Disk147(Media):
 def __init__(self,old=False,t=False,c=False):
    super().__init__()
    if not old:self.pages={}
    if t:
        for j in range(128):self.seed(mark(j),tag(j))
    if c:
        for addr in R:
            val=zlib.crc32(self.get(ROOT,1)) if old else 0x4d563031
            h=be(0x43593138,1,addr,EXT,val,N,513).ljust(508,b'\0')
            self.seed(addr,h+be(zlib.crc32(h)))
    self.fixed=self.get(ROOT,9)
 def counts(self):return len(self.writes),len(self.reads)
 def op(self,s,n,payload):
    assert 0<n<=65536 and n%512==0
    m=n//512;wr=payload is not None
    if not T<=s<T+131072:return super().op(s,n,payload)
    assert s+m<=T+131072
    if wr:
        off=(s-T)%1024
        if off==1023:assert n==512 and payload==tag((s-T)//1024) and not any(self.get(s,1))
        else:assert off+m<=1023 and (off or n==512)
        self.writes.append((s,m))
    else:self.reads.append((s,m))
    err=self.fault(wr,s,m) if self.fault else None
    if err=='fail':return -1
    if not wr:return self.get(s,m)
    if err=='corrupt':payload=bytes([payload[0]^1])+payload[1:]
    self.seed(s,payload)
    if err=='after':return -1
    return 0
def startup(d,x=None,driver=False,verbose=False):
    g=Unit(d,drivers=driver)
    w=len(d.writes);s=len(d.reads);a=time.monotonic()
    if verbose: print('Before:',items(g,'/'))
    for i in range(7000):
        g.tick()
        if traced(g):break
        if verbose and i in (1,700,1400,1800):
            print('poll',i,states(g),items(g,'/'))
        if any(g.mem(g.symbols['dirty109'],8)) or g.rd(g.symbols['wt_job'])==1:
            assert x
            for j in range(4000):
                sync(g,x.s,j%2)
                if not any(g.mem(g.symbols['dirty109'],8)) and g.rd(g.symbols['wt_job'])!=1:break
            else:raise AssertionError('TDM blocked')
    else:raise AssertionError(('startup blocked',states(g)))
    assert w==len(d.writes) and d.fixed==d.get(ROOT,9)
    print('mount PASS',i+1,'polls',len(d.reads)-s,'read calls, no writes',states(g),'model s',round(time.monotonic()-a,2))
    return g
def stage(g,path,b):
    t=g.ask(64,be(len(b))+path.encode()+b'\0')
    assert t[0]==1,(path,t)
    h=rig.val(t[1:])
    for off in range(0,len(b),32768):
        block=b[off:off+32768]
        assert g.ask(70,rig.block(h,block,off))==b'\1'+be(h,len(block),off)
    return be(h,len(b))
def sample():
    x=wav(1)[1]
    return x[:4]+be(1024,48000,0,511)+x[20:64]+x[64:1088]
if __name__=='__main__':
 print(rig.CANDIDATE,em.__file__)
 d=Disk147();g=startup(d,verbose=True)
 print(items(g,'/'),items(g,'/CYCLE'),items(g,'/TWIN'))
 data=sample();r=stage(g,'/TWIN/Test',data)
 assert not d.writes
 assert g.ask(65,r)==b'\1'+r
 print('check TWIN',states(g),len(d.writes));assert [s for s,m in d.writes[:128]]==[mark(k) for k in reversed(range(128))]
 assert g.ask(65,r)==b'\1'+r and len(d.writes)==132
 print('PASS first TWIN, duplicate close')
