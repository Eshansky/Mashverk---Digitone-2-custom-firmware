"""One triggered voice per fresh isolated DSP run."""
import synth_lab as lab
from synth_lab import dsp, sharcldr, sharc_run, Path, load, json, hashlib, struct
from dnfw.perc import live, program as P, machines as M
from dnfw.md import core
from dnfw.mnm import machines as MN, dpro
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke, word
fx.bind('../emulator/digikit-6f812e9/tools')

h=live.Harness()
tables=h.words | dpro.bench_words(h.L.md.mnm)
def play(mem,typ,knobs):
    h.mem.w.clear()
    if typ==5:
        h.set_controls(0,live.defaults('TRX-BD'))
        h.mem.put(M.FRAME+148,5)
    else:
        h.set_mnm(typ,knobs)
    r=sharc_run.Runner(mem,dsp.PERC_SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
    for a,v in (tables | h.mem.w).items():
        poke(r.state,a,v)
    for a,v in [(h.L.md.C['fill'],core.Z_N),(P.TRIG_WORD,65536),(P.NOTE_CELLS,live.bits(60.)),(P.BUFFERS,0x270000)]:
        poke(r.state,a,v)
    pcm=bytearray()
    steps=[]
    for i in range(4):
        r.state.pc_sw=dsp.PERC_SW
        poke(r.state,P.TRIG_WORD,65536 if not i else 0)
        status,pc,n=fx.run(r,100000,fx.Fixups(),[dsp.PING_SW])
        assert status=='stop',(status,pc,n)
        steps.append(n)
        pcm.extend(struct.pack('<32I',*(word(r.state,0x270000+4*k) for k in range(32))))
    return steps,pcm

data=Path('../builds/reference.syx').read_bytes()
assert hashlib.sha256(data).hexdigest()==lab.REFERENCE
ref=load(data).container.find(7).unpack()
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,lab.variant(ref,False,False,False))]
rows={}
for typ,k in [(5,None),*P.MNM_TYPES.items()]:
    name=MN.NAMES[k] if k is not None else 'TRX-BD'
    print(name,flush=True)
    (a,x),(b,y)=[play(m,typ,MN.DEFAULTS.get(name)) for m in images]
    assert x==y and any(x),(a,b,any(x),any(y))
    rows[name]=dict(reference=a,synth=b,saved=[i-j for i,j in zip(a,b)],pcm_sha256=hashlib.sha256(x).hexdigest())
    print(rows[name],flush=True)
(lab.OUT/'voices.json').write_text(json.dumps(rows,indent=2)+'\n')
