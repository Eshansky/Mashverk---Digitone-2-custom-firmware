"""Offline-only variant of LINK 1.09. All addresses are pinned to this exact build."""
from pathlib import Path
import hashlib,json,struct,re
from synth_lab import OUT,bootstream,dsp,load,REFERENCE,variant
from dnfw.waverider import coldfire as cf
from vo6_lab import ASM,DPRO,jump

def menu(section):
    from dnfw.mods import platform
    original,chunks=platform.split(section)
    assert platform.join(original,chunks)==section
    buf=bytearray(original)
    idx,chunk=next((i,platform.area.CodeChunk.unpack(b)) for i,(tag,b) in enumerate(chunks)
                   if tag==platform.area.CODE and int.from_bytes(b[:4],'big')==cf.MCHUNK)
    machines=bytearray(chunk.image)
    def target(addr):
        if cf.MCHUNK<=addr<cf.MCHUNK_END:
            return machines,addr-cf.MCHUNK
        return buf,addr-cf.BASE
    def get(addr,fmt):
        return struct.unpack_from('>'+fmt,*target(addr))[0]
    def put(addr,fmt,v):
        struct.pack_into('>'+fmt,*target(addr),v)
    base=get(cf.LIST_BEGIN+2,'I')
    n=len(cf.LIST_NEW)
    assert get(cf.LIST_END+2,'I')==base+4*n
    assert [get(base+4*i,'I') for i in range(n)]==list(cf.LIST_NEW)
    kept=[i for i in cf.LIST_NEW if i in (0,1,2,3,4,5,6,7,14,15,18,19,20)]
    assert len(kept)==13
    for i in range(n):
        put(base+4*i,'I',kept[i] if i<len(kept) else 0)
    for site in [cf.LIST_CAP,cf.LIST_ALLOC]:
        assert get(site+2,'H')==4*n
        put(site+2,'H',4*len(kept))
    put(cf.LIST_END+2,'I',base+4*len(kept))
    assert [get(base+i,'I') for i in range(0,get(cf.LIST_CAP+2,'H'),4)]==kept
    chunks[idx]=(platform.area.CODE,platform.area.CodeChunk(chunk.load,bytes(machines),chunk.bss,chunk.init).pack())
    result=platform.join(bytes(buf),chunks)
    assert platform.split(result)[1]==chunks
    return result,kept

def build(stream):
    if hashlib.sha256(stream).hexdigest()!='97899cdd9229ce0486645571ab63c7c042c0a274e343968e147b1015e4dfadc2':
        raise ValueError('Expected v1.09 synth lab')
    out=bytearray(stream)
    obj=dsp.objects()['perc']
    offs=json.loads(ASM.with_suffix('.json').read_text())['instruction_offsets']+[len(obj)]
    lines=[]; labels={}
    for line in ASM.read_text().splitlines():
        t=line.split('//')[0].strip()
        if t.endswith('.:'): labels[t[:-2]]=len(lines)
        elif t and not t.startswith('.'): lines.append(t)
    assert len(lines)==len(offs)-1
    def pc(i): return dsp.PERC_SW+offs[i]//2
    def code(i): return obj[offs[i]:offs[i+1]]
    def write(addr,b): bootstream.write_span(out,dsp.l2_sw_to_load(addr),b)
    # Machine 16 falls through to the existing non-PERC path. Keep other IDs intact.
    write(0xbe1acf,jump(0xbe1ad7))
    spans=[]
    for a,b in [('md_next_802','md_next_803'),('md_next_887','md_next_889'),
                ('md_next_983','md_next_984'),('md_next_1872','md_next_1891'),
                ('sub_vo6_mul','sub_trx1_mpyf'),('sub_vo6_tap','sub_fm_ramped')]:
        start,end=[pc(labels['wr_pk_'+x]) for x in (a,b)]
        head=jump(end) if a.startswith('md') else b''
        write(start,head+bytes(2*(end-start)-len(head)))
        spans.append((start+len(head)//2,end))
    def removed(addr): return any(lo<=addr<hi for lo,hi in spans)
    for i,line in enumerate(lines):
        m=re.search(r'(?:JUMP |I12 = )(0x[0-9a-f]+)',line)
        if m and not removed(pc(i)):
            assert not removed(int(m[1],16)+int(line.startswith('I12'))),(line,hex(pc(i)))
    # Reuse only the removed render area. Do not touch the previous L2 padding.
    cursor,end=spans[3]
    cursor+=32
    loops={'peak':0xbefd8f,**DPRO,'bd_env':0xbe6553,'bd_mix':0xbe6585,
           'pi_sd':0xbe9fc1,'pi_rs':0xbeb83d}
    info={}
    for name,top in loops.items():
        i=offs.index((top-dsp.PERC_SW)*2)
        j=lines.index(f'IF NE JUMP {top:#x};',i)
        n=int(lines[i-2].split()[-1][:-1],16)
        assert n in (16,32,37) and lines[i-1]==lines[j-1]
        assert lines[j-2]=='R0 = R0 - 1;' and lines[j-3].startswith('R0 = DM(')
        assert not any(re.search(r'\b[RF]0\b|JUMP|I12',s) for s in lines[i:j-3])
        group=1 if n==37 else 4
        init=code(lines.index(f'R0 = {n//group:#x};'))
        body=obj[offs[i]:offs[j-3]]
        if name=='peak':
            assert lines[i+2]=='R13 = 0x0;'
            init+=code(i+2)
            body=code(i)+code(i+1)+code(i+3)+code(i+4)
        branch=code(j)[:2]+jump(cursor+len(init)//2)[2:]
        fragment=init+body*group+code(j-2)+branch+code(j-1)+jump(pc(j+1))
        assert cursor+len(fragment)//2+32<end
        write(pc(i-2),jump(cursor))
        write(cursor,fragment)
        info[name]=dict(entry=cursor,original=top,iterations=n,size=len(fragment))
        cursor+=len(fragment)//2
    return bytes(out),dict(loops=info,removed_bytes=sum((b-a)*2 for a,b in spans),used_bytes=sum(x['size'] for x in info.values()))

if __name__=='__main__':
    data=Path('../builds/reference.syx').read_bytes()
    assert hashlib.sha256(data).hexdigest()==REFERENCE
    fw=load(data).container
    ui,ids=menu(fw.find(3).unpack())
    image,meta=build(variant(fw.find(7).unpack(),False,False,False))
    meta['menu_ids']=ids
    (OUT/'instrument-section3.bin').write_bytes(ui)
    (OUT/'instrument-section7.bin').write_bytes(image)
    (OUT/'instrument.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(meta)
