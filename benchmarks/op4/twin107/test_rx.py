"""Run real router and receiver from the staged .syx. No hardware."""
from rig import *
import sys,random,wave,os,time
SAMPLE=orig()
P=b'/transfers-261225/bass\0'
def reserve(g,p=P,x=SAMPLE):
    a=g.ask(0x40,be(len(x))+p);assert a[0]==1 and val(a[5:])==len(x),a
    return val(a[1:])
def upload(g,x,path,step=32768,legacy=False):
    t=reserve(g,path,x)
    for k in range(0,len(x),step):
        part=x[k:k+step]
        req=(be(t,len(part),k)+part) if legacy else block(t,part,k)
        assert g.ask(0x42 if legacy else 0x46,req)==b'\1'+be(t,len(part),k)
    assert g.ask(0x41,be(t,len(x)))==b'\1'+be(t,len(x))
    return t
def fetch(g,path,x,checked=True):
    a=g.ask(0x30,path)
    assert a[0]==1 and val(a[5:])==len(x)
    t=val(a[1:]);out=bytearray()
    while len(out)<len(x):
        part=g.ask(0x36 if checked else 0x32,be(t,32768,len(out)))
        p=part[17 if checked else 13:]
        assert len(p) and part[:13]==b'\1'+be(t,len(p),len(out))
        if checked:assert val(part[13:])==zlib.crc32(p,0xffffffff)
        out+=p
    assert g.ask(0x31,be(t))==b'\1'
    assert out==x
def fixture(n):
    assert n%2==0 and n>=66
    return be(0,n-64,48000,0,(n-64)//2-1,0x7f000000)+bytes(40)+(bytes(range(256))*((n+255)//256))[:n-64]
def check(g):
    start=time.monotonic()
    ping=g.ask(1);assert ping[0]==43 and ping[2+ping[1]:]==b'Digitone II\0'
    assert set(ping[2:2+ping[1]])==set((LAB/'dn.bin').read_bytes())|{5,16,34,48,49,50,54,64,65,66,70}
    print('Device',ping[0],'commands',ping[1],ping[2:2+ping[1]].hex())
    assert g.ask(9,b'sample_file.interleaved_stereo_support\0')==b'\1\0'
    assert g.ask(9,b'sample_file.mono_support\0')==b'\1\1'
    assert g.ask(9,b'sample_file.sample_rates\0')==b'\x0448000\0'
    assert g.ask(5,b'\1')==b'\1'+be(0,CAP,0,CAP)
    for op in (LAB/'dn.bin').read_bytes():
        if op!=1:assert g.ask(op,b'midi.rpc_file_chunk_size_max\0' if op==9 else b'012345') is None
    assert g.ask(1,port=3)=='ignored' and g.ask(1,port=4)==ping
    print('Original dispatch: 21 stock opcodes preserved, MIDI DIN ignored, USB 2/4 OK')
    assert not g.ask(0x10,b'/\0')
    assert g.ask(0x22,P)[0]==0
    t=reserve(g)
    first=block(t,SAMPLE[:32768])
    assert not g.ask(0x46,first[:-1]+bytes([first[-1]^2]))[0]
    assert not g.ask(0x46,block(t,b'xx',32768))[0]
    assert not g.ask(0x46,block(t+1,b'xx'))[0]
    assert not g.ask(0x46,block(t,b'xx',0xffffffff))[0]
    assert not g.ask(0x41,be(t,len(SAMPLE)))[0]
    assert g.ask(0x46,first)[0]
    assert not g.ask(0x10,b'/\0')
    assert not g.ask(0x30,P)[0]
    assert not g.ask(0x46,block(t,b'xxx'))[0]
    # same sample after cancellation: a new writer invalidates the old token
    t2=reserve(g)
    assert t!=t2 and g.ask(0x46,first)[0]==0
    for k in range(0,len(SAMPLE),32768):
        x=SAMPLE[k:k+32768]
        part=block(t2,x,k)
        for _ in range(2):
            assert g.ask(0x46,part)==b'\1'+be(t2,len(x),k)
        assert g.ask(0x10,b'/\0')==b''
    for _ in range(2):assert g.ask(0x41,be(t2,len(SAMPLE)))==b'\1'+be(t2,len(SAMPLE))
    assert g.rd(g.bss+64*76)==1
    assert g.mem(BANK,len(SAMPLE))==SAMPLE
    assert g.ask(0x10,b'/\0')==be(zlib.crc32(SAMPLE),len(SAMPLE))+b'\0Fbass\0'
    assert g.ask(0x22,b'/bass\0')==b'\1'+be(zlib.crc32(SAMPLE),len(SAMPLE))
    fetch(g,b'/bass\0',SAMPLE)
    fetch(g,P,SAMPLE,False)
    assert not g.ask(0x40,be(len(SAMPLE))+P)[0]
    print('bass.wav',len(SAMPLE)-64,'PCM bytes preserved. 8 blocks, CRC, retries, interrupted upload, readback 0x36 and 0x32: PASS')
    for d in [be(480066)+P,be(67)+P,be(64)+P,be(480064)+b'/\0',be(70)+b'/no-nul',be(70)+b'x'*64+b'\0']:
        assert not g.ask(0x40,d)[0]
    for i in [0,1,6,10]:
        x=bytearray(fixture(200));x[i]^=1
        h=reserve(g,b'/wrong\0',x)
        assert not g.ask(0x46,block(h,x))[0]
        assert not g.ask(0x41,be(h,len(x)))[0]
    assert g.rd(g.bss+64*76)==1
    x=fixture(66)
    upload(g,x,b'/small\0',1,True);fetch(g,b'/small\0',x)
    x=fixture(480064)
    upload(g,x,b'/full\0');fetch(g,b'/full\0',x)
    for j in range(3,64):
        upload(g,fixture(74),('/%02d'%j).encode()+b'A'*60+b'\0')
    assert not g.ask(0x40,be(72)+b'/over\0')[0]
    assert g.ask(5)[1:9]==bytes(8)
    assert g.mem(BANK,len(SAMPLE))==SAMPLE
    assert len(g.ask(0x10,b'/\0'))>4400
    assert not g.disk
    print('Min/max file, bad header, one-byte blocks, 64 slots, refusal of 65th, first sample intact. No eMMC calls. PASS',round(time.monotonic()-start,2),'s')
if __name__=='__main__':
    g=Rig(ROOT/sys.argv[1] if len(sys.argv)>1 else None)
    check(g)
