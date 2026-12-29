"""VO-6 differential tests on consecutive isolated blocks with fresh inputs per case."""
from pathlib import Path
import math, json, struct
from synth_lab import OUT, dsp, sharcldr, sharc_run
from dnfw.md import machines as MD
from dnfw.perc import live, program as P, machines as M
from dnfw.md import core
from dnfw.mnm import machines as MN, dpro
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke, word

fx.bind('../emulator/digikit-6f812e9/tools')
h=live.Harness()
cache={}
tables=h.words | dpro.bench_words(h.L.md.mnm)
def runner(mem,knobs,note,typ,drum=None):
    h.mem.w.clear()
    if drum is None:
        h.set_mnm(typ,knobs)
    else:
        h.set_controls(MD.ORDER.index(drum),live.defaults(drum))
        h.mem.put(M.FRAME+148,5)
    if id(mem) not in cache:
        base=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000,'M6':1,'M14':1},
                       explicit_memory_model=True,approx_recips=True)
        for a,v in tables.items():
            poke(base.state,a,v)
        cache[id(mem)]=base
    r=cache[id(mem)].fresh_call(dsp.PERC_SW)
    for a,v in h.mem.w.items():
        poke(r.state,a,v)
    for a,v in [(h.L.md.C['fill'],core.Z_N),(P.NOTE_CELLS,live.bits(float(note))),(P.BUFFERS,0x270000)]:
        poke(r.state,a,v)
    return r

def step(r,trig,entries):
    r.state.pc_sw=dsp.PERC_SW
    poke(r.state,P.TRIG_WORD,65536 if trig else 0)
    for k in range(32):
        poke(r.state,0x270000+4*k,0)
    fix=fx.Fixups()
    hits=dict.fromkeys(entries,0)
    for name,addr in entries.items():
        def count(_,key=name):
            hits[key]+=1
        fix.hooks[addr]=count
    status,pc,n=fx.run(r,150000,fix,[dsp.PING_SW])
    assert status=='stop',(status,pc,n)
    def read(base,size):
        return tuple(word(r.state,base+k) for k in range(0,size,4))
    return n,hits,read(0x270000,128),read(h.L.md.state,core.MD_STRIDE),read(h.L.state,128)

