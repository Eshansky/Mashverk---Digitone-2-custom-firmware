"""Compare audio buffers and memory traffic using the replayed pointer setup."""
from pathlib import Path
import tempfile, hashlib, json, math
import synth_lab as lab
import sharc_waverider_m5 as m
from dnfw.mnm import machines as mm

dk = m.m1.Digikit(Path('../emulator/digikit-6f812e9'))
m.fx.bind(str(Path('../emulator/digikit-6f812e9/tools')))
m.m4.IMAGE = Path('../firmware/Digitone_II_OS1.11.syx').resolve()
stock = m.m1.dn2_section7(m.m4.IMAGE)
sound, machines = m.m4.init_sound(m.m4.IMAGE)
with tempfile.TemporaryDirectory(dir=m.OUT) as tmp:
    snap, source = m.snapshot_path(dk, stock, Path(tmp))
import sys
assert sys.argv[1]=='track-l2'
image=(lab.OUT/'track-l2-section7.bin').read_bytes()
init=m.init_on(snap,source,m.Image(dk,image),warm=True)
from plate_idle import warm
from fx_l2 import build,OLD,NEW,SIZE
from collections import Counter
import sharc_core.memory as mem
L2=0x200ac000
assert m.dsp.PLATE_L2_LOAD+len(m.dsp.objects()['plate'])+256<=L2<L2+2048<=m.dsp.PLATE_SAVE_L2
base=m.V.TRACK_BUFFERS
word=m.m2.word
poke=m.m2.poke
warm(init.state,poke)
orig=[word(init.state,base+4*t) for t in range(16)]
assert orig==[orig[0]+128*t for t in range(16)]
def make_frame(kind,b):
    f=m.FR.init_frame(sound,4)
    for t in range(16):
        f.put(0xa5a+t*2,t)
    if kind=='sid':
        f.header(m.FR.MACHINE,0,6)
        f.sound(0,m.mnm_words(list(mm.NAMES).index('SID 6581')))
        if b==1: f.trigger(0)
    if kind=='mixed':
        for t,k in enumerate([6,7,5,0,1,2,3,19]):
            f.header(m.FR.MACHINE,t,k)
            f.sound(t,machines.get(k,{}))
            if k==5: f.sound(t,m.perc_words(m.PM.NAMES.index('TRX-BD')))
            if k in mm.TYPES: f.sound(t,m.mnm_words(list(mm.TYPES).index(k)))
            if b==1: f.trigger(t)
    return f.to_bytes()

def trial(kind,move):
    section=build(image) if move else image
    state=m.init_on(snap,source,m.Image(dk,section),warm=True)
    warm(state.state,poke)
    # Replay the stock pointer setup from the patched section on a separate
    # state, then copy both tables into the post-init snapshot.
    r=state.fresh_call(0x1c14b2,regs={'M6':1,'M14':1})
    status,pc,n=m.fx.run(r,1500,m.fx.Fixups(),[0x1c1586])
    assert status=='stop',(status,pc,n)
    for t in range(16):
        for a in (base+4*t,0x257ea8+(t//2)*16+4*(t%2)):
            v=word(r.state,a)
            assert v==L2+t*128
            poke(state.state,a,v)
    if move: assert all(word(state.state,L2+j*4)==0 for j in range(512))
    area=NEW if move else OLD
    # Replay the FX initializer on the same starting snapshot for both paths.
    initfx=state.fresh_call(0x1c168c,regs={'M6':1,'M14':1,'I6':0x2d5000,'I7':0x2d5000})
    status,pc,n=m.fx.run(initfx,250000,m.fixups({}),[0x1c169c])
    assert status=='stop',(status,pc,n)
    def area_words(s):return [word(s,area+k) for k in range(0,SIZE,4)]
    for k,v in enumerate(area_words(initfx.state)):
        assert isinstance(v,int)
        poke(state.state,area+k*4,v)
    old=Counter()
    def trace(fn,tag):
        def access(s,a,*args,**kw):
            addr=mem._concrete_address(a)
            if counts['on'] and addr is not None and OLD<=addr<OLD+SIZE:  
                old[hex(s.pc_sw)+' '+tag]+=1
                if move and tag=='_dm_read':
                    assert addr<OLD+40 and s.pc_sw==0xb83f3b
                    counts['on']=False
                    assert word(s,addr)==word(s,NEW+addr-OLD)
                    counts['on']=True
            return fn(s,a,*args,**kw)
        return access
    counts,undo=m._count_memory()
    mods=[]
    for key in ('_dm_read','_dm_write'):
        fn=getattr(m.fx,key)
        wrapped=trace(fn,key)
        for mod in list(sys.modules.values()):
            if getattr(mod,key,None) is fn:
                mods.append((mod,key,fn));setattr(mod,key,wrapped)
    rows=[]
    try:
        for b in range(3 if kind=='midi' else 4):
            old.clear()
            for k in ('L1','L2','DDR'): counts[k]=0
            counts['on']=True
            r=m.m4.unpack_call(state,make_frame(kind,b))
            samples={}
            def capture(tag):
                def hook(r):
                    save=counts['on']
                    counts['on']=False
                    samples[tag]=[word(r.state,word(r.state,base+4*t)+4*j) for t in range(16) for j in range(32)]
                    counts['on']=save
                return hook
            res=m.fx.run(r,8000000,m.fixups({m.LOOP_RESUME:capture('synth'),m.dsp.PLATE_SW:capture('fx')}))
            counts['on']=False
            assert res[0]=='halt' and res[1].pc_sw==m.m4.UNPACK_RETURN,res[:2]
            capture('end')(r)
            assert all(word(r.state,base+4*t)==(L2+128*t) for t in range(16))
            samples['fxstate']=area_words(r.state)
            samples['stereo']=[word(r.state,0x257ee8+4*j) for j in range(1024)]
            samples['plate']=[word(r.state,m.PLATE_OUT_L+4*j) for j in range(64)]
            if move: assert sum(old.values())==20,old.most_common(4)
            rows.append(dict(n=res[2],DDR=counts['DDR'],L2=counts['L2'],old=sum(old.values()),samples=samples))
            print(kind,move,b,res[2],counts['DDR'],counts['L2'],sum(old.values()),old.most_common(3),flush=True)
            state=r
    finally:
        for mod,key,fn in mods: setattr(mod,key,fn)
        undo()
    (lab.OUT/f'fx-check-{kind}-{move}.json').write_text(json.dumps(rows))
for name in sys.argv[3:]:
    trial(name,int(sys.argv[2]))
