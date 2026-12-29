"""Offline v1.09 TRX-CP variant. Keep all envelope products and both HP filters exact."""
import hashlib,struct,json
from synth_lab import bootstream,dsp,OUT
from vo6_lab import jump,ASM

BASE='f8ba0254f5091278ff6f2b3173810aec5a514e1b2bb30e09dfc968eff59a2057'
def build(image):
    if hashlib.sha256(image).hexdigest()!=BASE:
        raise ValueError('Run instrument.sh build on the pinned version first')
    # Return PCs are absolute in perc.asm, each preceding JUMP is 3 program words.
    result=bytearray(image)
    for ret in [0xbe6e49,0xbe6e54,0xbe6e5e,0xbe6f55,0xbe6f60]:
        old,new=(0xbf06bd,0xbf07fa) if ret==0xbe6e5e else (0xbf06f4,0xbf0856)
        at=dsp.l2_sw_to_load(ret+1-3)
        assert bootstream.read_span(image,at,6)==jump(old)
        bootstream.write_span(result,at,jump(new))
    return bytes(result)

def entry():
    lines=ASM.read_text().split('wr_pk_md_render_4_1008.:')[0].splitlines()
    n=sum(1 for line in lines if (s:=line.split('//')[0].strip()) and not s.startswith('.') and not s.endswith(':'))
    return dsp.PERC_SW+json.loads(ASM.with_suffix('.json').read_text())['instruction_offsets'][n]//2

if __name__=='__main__':
    from voice_fixture import runner,step,sharcldr,sharc_run,fx,poke,word,h,core
    import clap_audio as audio
    import numpy as np
    out=audio.out
    ref=(OUT/'instrument-section7.bin').read_bytes()
    candidate=build(ref)
    images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
    start=entry()
    report={}
    for name in ('Default','Rate0','Hard','Room'):
        knobs=audio.cases[name]
        inputs=audio.init(knobs)
        counts=[]
        for mem,mask in zip(images,(0,11)):
            r=sharc_run.Runner(mem,start,regs={'I3':h.L.md.state,'M6':1,'M14':1},
                              explicit_memory_model=True,approx_recips=True)
            poke(r.state,h.L.md.C['mdb'],h.L.md.state)
            for i,v in enumerate(inputs):
                poke(r.state,h.L.md.state+4*i,int(v))
            target=audio.audio(inputs,mask,3)
            total=0
            for i in range(3):
                r.state.pc_sw=start
                status,pc,n=fx.run(r,70000,fx.Fixups(),[0xbefd7f])
                assert status=='stop',(status,pc,n)
                total+=n
                samples=np.array([word(r.state,h.L.md.state+4*(core.OUT0+k)) for k in range(32)],dtype=np.uint32).view(np.float32)
                assert np.array_equal(samples,target[32*i:32*i+32]),(mask,name,i,samples[:4],target[32*i:32*i+4],max(abs(samples-target[32*i:32*i+32])))
            counts.append(total)
        report[name]=counts
        print(name,counts,flush=True)
    full=[]
    for mem in images:
        r=runner(mem,None,60,5,'TRX-CP')
        total=0; pcm=[]
        for i in range(8):
            row=step(r,i==0,{})
            total+=row[0]
            pcm.extend(row[2])
        full.append((total,np.array(pcm,dtype=np.uint32).view(np.float32).astype(float)))
    assert all(np.isfinite(x).all() and np.any(x) for _,x in full)
    report['voice']=[x[0] for x in full]
    report['voice_snr']=float(10*np.log10(np.sum(full[0][1]**2)/np.sum((full[0][1]-full[1][1])**2)))
    print(report,flush=True)
    (out/'dsp.json').write_text(json.dumps(report,indent=2))
    (out/'clap-section7.bin').write_bytes(candidate)
