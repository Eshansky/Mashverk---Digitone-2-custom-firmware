"""Cross WAVE read-window and phase boundaries, including odd widths."""
from mnm_fast import OUT,build,labels,pc,lines,idx,json
from voice_fixture import runner,step,sharcldr,h,poke
ref=(OUT/'drum-fast-section7.bin').read_bytes()
images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,build(ref))]
entries={'next':pc(labels['wr_pk_loop_1841']+10),'phase':pc(labels['wr_pk_loop_1841']+48)}
rows=[]
for wp in (0,1,63,127):
    pair=[runner(m,[112,wp,0,96,0,0,0,64],93,7) for m in images]
    for i in range(5):
        if i==2:
            for r in pair: poke(r.state,h.L.md.state+4*64,(511<<21)+12345)
        a,b=[step(r,i==0,entries if j==0 else {}) for j,r in enumerate(pair)]
        assert a[2:]==b[2:],(wp,i)
        rows.append([wp,i,a[1]])
    print(wp,rows[-5:],flush=True)
(OUT/'mnm-edges.json').write_text(json.dumps(rows,indent=2))
