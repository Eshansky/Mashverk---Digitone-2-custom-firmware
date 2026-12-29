from model147 import *
def verify(g,x,ts,cs):
    assert items(g,'/TWIN')=={b'Sample':('F',zlib.crc32(ts),len(ts))}
    assert items(g,'/CYCLE')=={b'All Waves':('F',zlib.crc32(cs),len(cs))}
    em.fetch(g,b'/TWIN/Sample\0',ts)
    check(x,0,10000,cs)
    src=np.frombuffer(ts[64:],'>i2').astype('f')/32768
    assert x.s.mem.r(e.DIR)==len(src)
    a=np.fromiter((x.s.mem.r(e.RAM+4*j) for j in range(len(src))),dtype='<u4').view('<f4')
    assert np.array_equal(a,src)
    assert tst(g)[:2]==(4,2) and tst(g)[4:6]==(1,1) and g.status()[4:9]==(1,0,0,0,3)
def dual(order,old=False,driver=False):
    print('test',order, 'existing sampler',old,'controller',driver)
    d=Disk147(old)
    g=startup(d,driver=driver)
    x=new();ts=sample();cs=wav(1)[1]
    assert items(g,'/')=={b'TWIN':('D',0,0), b'CYCLE':('D',0,0)}
    assert not g.ask(124,ARM)[0] and not g.ask(124,CHK)[0] and not g.ask(124,em.ARM)[0]
    assert not g.ask(64,be(len(cs))+b'/transfers-261228/WT001-10000-Test\0')[0]
    assert not g.ask(64,be(len(cs))+b'/WT001-10000-Test\0')[0]
    for path,buf in [('/TWIN/Sample',ts),('/CYCLE/All Waves',cs)]:
        assert not g.ask(32,path.encode()+b'\0')[0]
        t=g.ask(64,be(len(buf))+path.encode()+b'\0');assert t[0]==1
        h=rig.val(t[1:])
        assert not g.ask(65,be(h,len(buf)))[0]
        bad=rig.block(h,buf)
        assert not g.ask(70,bad[:-1]+bytes([bad[-1]^2]))[0]
        assert not g.ask(70,rig.block(h,buf[:8]+be(44100)+buf[12:]))[0]
        end=stage(g,path,buf)
        assert not g.ask(65,end,port=4)[0] and not d.writes
        assert not g.ask(65,end[:-1]+b'\1')[0]
    assert not d.writes
    print('PASS old enable commands, implicit Drop, delete, non-USB, bad CRC, sample rate, incomplete or abandoned transfers write nothing')
    for i,k in enumerate(order):
        if k=='T':
            send(g,x,'/TWIN/Sample',ts,False)
            assert [s for s,m in d.writes if T<=s<T+131072 and (s-T)%1024==1023]==[mark(k) for k in reversed(range(128))]
            if not i:assert all(T<=s<T+131072 for s,m in d.writes)
        else:
            send(g,x,'/CYCLE/All Waves',cs)
            assert [s for s,m in d.writes if s in R]==[A,B]
            if not i:assert all(s>=A for s,m in d.writes)
        assert d.get(ROOT,9)==d.fixed
        if not i:
            old_pages=d.pages.copy();x=new();g=startup(d,x)
            assert d.pages==old_pages
            print('PASS isolated first upload and power cycle, other volume untouched')
    verify(g,x,ts,cs)
    keep=d.pages.copy();y=new();h=startup(d,y)
    verify(h,y,ts,cs)
    assert d.pages==keep
    print('PASS both banks, readback, directory, CRC, SHARC PCM bit exact after restart',order)
    send(h,y,'/TWIN/Sample',ts,False)
    send(h,y,'/CYCLE/All Waves',cs)
    assert len([s for s,m in d.writes if s in R or (T<=s<T+131072 and (s-T)%1024==1023)])==130
    assert not any((ROOT<=s<ROOT+9) for s,_ in d.writes)
    assert h.ask(32,b'/TWIN/Sample\0')==b'\1'
    drain(h,y)
    assert not items(h,'/TWIN') and items(h,'/CYCLE')
    print('PASS replace no relabel, delete sample, wave retained')
if __name__=='__main__':
    print(rig.CANDIDATE,hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest())
    dual('TC');gc.collect()
    dual('CT',True);gc.collect()
    dual('CT',False,True)
    print('ALL PASS')
