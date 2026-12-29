"""Power loss and foreign-media tests. Every guest boots the same staged executable.
Cache just the immutable decompressed code. RAM, eMMC and peripheral state never shared."""
from model147 import *
import functools
def cache():
 orig=rig.load
 @functools.lru_cache(1)
 def load(raw):
    fw=orig(raw)
    from types import SimpleNamespace as ns
    c=fw.container.find(3).unpack()
    def section(k):
        assert k==3
        return ns(unpack=lambda:c)
    return ns(container=ns(find=section))
 rig.load=load
def reject(g,t):
    path=b'/TWIN/Bass\0' if t else b'/CYCLE/Blank\0'
    assert not g.ask(64,be(4160)+path)[0]
    assert not g.ask(32,path)[0]
    assert not g.d.writes
def fails(d,t,err,sector,remaining=0):
    x=new()
    g=startup(d)
    assert len(d.writes)==0
    d.fault=lambda wr,s,m:err if wr and s==sector else None
    path='/TWIN/Bass' if t else '/CYCLE/Basic'
    src=sample() if t else wav(1)[1]
    end=stage(g,path,src)
    assert not g.ask(65,end)[0]
    assert d.writes[-1]==(sector,1)
    count=len(d.writes)
    assert not g.ask(65,end)[0] and len(d.writes)==count
    assert not g.ask(64,be(len(src))+path.encode()+b'\0')[0]
    assert not d.get(T,1).strip(b'\0') and not d.get(A+1,1).strip(b'\0')
    d.fault=None;d.writes.clear()
    h=startup(d)
    if err=='corrupt':
        reject(h,t);print('PASS torn marker remains protected',path,hex(sector));return
    send(h,x,path,src,not t)
    assert d.get(ROOT,9)==d.fixed
    n=sum(1 for s,l in d.writes if s in R or T<=s<T+131072 and (s-T)%1024==1023)
    assert n==remaining,(n,remaining)
    print('PASS resume without rewriting valid markers',path,err,hex(sector),'labels remaining',n)
def main():
    cache()
    print(rig.CANDIDATE,hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest())
    d=Disk147();g=Unit(d);g.wr(0x4461b6b0,N-1);g.tick()
    assert not d.writes and not d.reads and states(g)[0][0]==5 and g.status()[0]==7
    reject(g,True);reject(g,False)
    print('PASS wrong geometry, no IO')
    d=Disk147();g=Unit(d);g.wr(0x4461b68c,0);g.tick()
    assert not d.writes and not d.reads
    reject(g,True);reject(g,False)
    g.wr(0x4461b68c,1)
    for i in range(6):g.tick()
    reject(g,True);reject(g,False);assert b'CHECK TWIN' in next(iter(items(g,'/')))
    print('PASS not ready or busy, no implicit activation')
    for sector in [ROOT,ROOT+1,A,A+EXT-1,B+EXT-1,T,T+131070,mark(0),mark(78)]:
        d=Disk147(t=sector>=ROOT,c=sector<ROOT)
        d.seed(sector,bytes(511)+b'X')
        d.fixed=d.get(ROOT,9);before=d.pages.copy()
        g=startup(d);reject(g,sector<ROOT)
        assert before==d.pages
        print('PASS foreign bytes',hex(sector));gc.collect()
    for pos in [T+128,B+128]:
        d=Disk147(t=pos>=ROOT,c=pos<ROOT)
        d.fault=lambda wr,s,m:'fail' if not wr and s==pos else None
        g=startup(d);reject(g,pos<ROOT)
        print('PASS read error',hex(pos))
    for data in [legacy(370*1024*1024),legacy()[:-1]+b'x']:
        d=Disk147(t=True)
        d.seed(ROOT,data);d.fixed=data
        reject(startup(d),False)
        print('PASS old volume overlaps CYCLE or corrupt catalogue')
    for t in (False,True):
        d=Disk147(t=not t,c=t)
        g=startup(d)
        end=stage(g,'/TWIN/Bass' if t else '/CYCLE/WT001-10000-X',sample() if t else wav(1)[1])
        d.seed(mark(127) if t else A,bytes(511)+b'!')
        assert not g.ask(65,end)[0] and not d.writes
        print('PASS foreign label appeared after scan, no write')
    d=Disk147(t=True);g=startup(d)
    end=stage(g,'/CYCLE/Switch',wav(1)[1])
    d.seed(ROOT,legacy());assert not g.ask(65,end)[0] and not d.writes
    print('PASS media identity changed before close')
    for t,err,sector,n in [(True,'fail',mark(62),63),(True,'after',mark(0),0),(True,'corrupt',mark(77),0),
                          (False,'fail',B,1),(False,'corrupt',B,0)]:
        fails(Disk147(t=not t,c=t),t,err,sector,n)
        gc.collect()
    print('ALL FAULT TESTS PASS')
if __name__=='__main__':main()
