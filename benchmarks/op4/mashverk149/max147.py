"""Online paths with a healthy sibling, max-sized objects, sparse simulated eMMC only."""
from first_test147 import *
from fault147 import cache
cache()
def bounds():
    print('check largest allowed PCM with the actual CF and SHARC')
    d=Disk147();x=new();g=startup(d,x)
    ts=em.fixture(480064);cs=wav(2)[1];assert len(cs)==262208
    bad=be(len(ts)+2)+b'/TWIN/TooLong\0'
    assert not g.ask(64,bad)[0] and not g.ask(64,be(len(cs)+4096)+b'/CYCLE/TooLong\0')[0]
    assert not d.writes
    send(g,x,'/CYCLE/All Waves',cs)
    send(g,x,'/TWIN/Sample',ts,False)
    verify(g,x,ts,cs);y=new();h=startup(d,y);verify(h,y,ts,cs)
    print('PASS TWIN 240000 samples, CYCLE 64 frames, after restart bit exact')
def sibling():
    d=Disk147();d.seed(ROOT,b'FOREIGN'.ljust(512,b'X'))
    d.fixed=d.get(ROOT,9);g=startup(d);x=new()
    assert b'CYCLE BLOCKED' in items(g,'/CYCLE')
    send(g,x,'/TWIN/Unrelated',sample(),False)
    send(g,x,'/TWIN/Unrelated',wav(1)[1],False)
    assert all(T<=s<T+131072 for s,_ in d.writes)
    y=new();h=startup(d,y)
    em.fetch(h,b'/TWIN/Unrelated\0',wav(1)[1])
    assert h.ask(32,b'/TWIN/Unrelated\0')==b'\1'
    drain(h,y)
    assert not items(h,'/TWIN')
    print('PASS blocked CYCLE: TWIN create, update, playback memory, reboot and delete')
    d=Disk147();d.seed(T+121001,bytes(511)+b'X')
    g=startup(d);x=new()
    assert b'TWIN BLOCKED' in items(g,'/TWIN')
    send(g,x,'/CYCLE/Harmonic',wav(1)[1])
    y=new();h=startup(d,y)
    check(y,0,10000,wav(1)[1])
    assert all(s>=A for s,_ in d.writes) and d.get(T+121001,1)==bytes(511)+b'X'
    print('PASS blocked TWIN: CYCLE create, reboot and playback memory')
bounds();gc.collect();sibling()
