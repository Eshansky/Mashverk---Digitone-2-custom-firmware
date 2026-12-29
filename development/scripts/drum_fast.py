"""Local offline SHARC experiment for the pinned 1.09 percussion image."""
import hashlib,json,re
from synth_lab import OUT,dsp,bootstream
from vo6_lab import ASM,jump
obj=dsp.objects()['perc']
offs=json.loads(ASM.with_suffix('.json').read_text())['instruction_offsets']+[len(obj)]
lines=[]; labels={}
for line in ASM.read_text().splitlines():
    t=line.split('//')[0].strip()
    if t.endswith('.:'): labels[t[:-2]]=len(lines)
    elif t and not t.startswith('.'): lines.append(t)
def pc(i): return dsp.PERC_SW+offs[i]//2
def code(i): return obj[offs[i]:offs[i+1]]
def ins(t): return code(lines.index(t+';'))
def idx(a): return offs.index((a-dsp.PERC_SW)*2)

def dm(reg,k,store=False):
    # Long indexed transfer relative to I3, in 32-bit words.
    assert 0<=k<256
    return bytes([reg,0xa6+store,0,0,k,0])

def modes(i,addr):
    assert lines[i:i+21]==lines[idx(0xbea672):idx(0xbea672)+21]
    init=ins('R0 = 0x8')
    for n,r in [(2,13),(4,14)]:
        assert code(i+n)[:2]==bytes([12,15])
        init+=bytes([r])+code(i+n)[1:]
    body=b''
    for n in range(21):
        if n in (2,4,15,17): continue
        b=code(i+n)
        if n in (3,5,16,18):
            assert b[2]&15==12
            b=b[:2]+bytes([b[2]+(1 if n in (3,16) else 2)])+b[3:]
        body+=b
    return init+body*4+code(i+22)+code(i+24)[:2]+jump(addr+len(init)//2)[2:]+code(i+23)+jump(pc(i+25))

def cymbal():
    # W[32:52] is unused by CY. Refresh all 20 coefficients every block.
    i=labels['wr_pk_loop_1219']
    setup=body=b''
    slot=32
    while i<labels['wr_pk_ret_1227']:
        if not lines[i].startswith('R13 = '):
            body+=code(i)
            i+=1
            continue
        base=64+int(lines[i].split()[-1][:-1],16)//4
        sub=idx(int(lines[i+4].split()[-1][:-1],16))
        assert lines[i+1:i+3]==['R13 = R13 + R11;', 'I1 = R13;']
        assert sub in (labels['wr_pk_sub_trx_hp1f'],labels['wr_pk_sub_trx_res2f'])
        i+=5
        def direct(j):
            t=lines[j]
            if 'I1' not in t: return code(j)
            k=int(re.search(r'DM\((\d+), I1\)',t)[1])
            r=int(re.search(r'R(\d+)',t)[1])
            return dm(r,base+k,t.startswith('DM'))
        while lines[sub]!='JUMP (M14, I12);':
            if lines[sub+1]=='R12 = 0x45800000;':
                reg=int(lines[sub][1])
                setup+=b''.join(direct(j) for j in range(sub,sub+5))+dm(reg,slot,True)
                body+=dm(reg,slot)
                slot+=1
                sub+=5
            else:
                body+=direct(sub)
                sub+=1
    assert slot==52
    return setup,body+jump(pc(i))

def build(ref):
    if hashlib.sha256(ref).hexdigest()!='c2833a055553aeca5de6cb92af14ca6fc5938f51c7a1a2e25eae847751b5eab5':
        raise ValueError('Expected clap-section7.bin')
    out=bytearray(ref)
    loops=json.loads((OUT/'instrument.json').read_text())['loops']
    cursor=max(v['entry']+v['size']//2 for v in loops.values())+16
    def write(a,b):
        at=dsp.l2_sw_to_load(a)
        bootstream.write_span(out,at,b)
        assert bootstream.read_span(out,at,len(b))==b
    def install(i,b):
        nonlocal cursor
        assert cursor+len(b)//2<pc(labels['wr_pk_md_next_1891'])
        assert not any(bootstream.read_span(out,dsp.l2_sw_to_load(cursor),len(b)))
        assert bootstream.read_span(out,dsp.l2_sw_to_load(pc(i)),6)==obj[offs[i]:offs[i]+6]
        write(pc(i),jump(cursor))
        write(cursor,b)
        cursor+=len(b)//2
    for top in (0xbea672,0xbebed9):
        i=idx(top)
        install(i-2,modes(i,cursor))
    setup,body=cymbal()
    i=labels['wr_pk_loop_1219']
    install(i-2,setup+code(i-2)+code(i-1))
    install(i,body)
    # W20..51, two independent groups of four resonators. W52..58 hold
    # raw keys and validity. Voice reset and machine changes clear W.
    def guard(keys,flag,hit,miss):
        checks=[(ins('R0 = 0x1'),flag)]+keys
        cmp=ins('COMP(R0, R1)')
        ne=code(idx(0xbea672)+24)[:2]
        prefix=[load+dm(1,k)+cmp for load,k in checks]
        dest=cursor+(sum(len(p)+6 for p in prefix)+len(hit))//2
        test=b''.join(p+ne+jump(dest)[2:] for p in prefix)
        save=b''.join(load+dm(0,k,True) for load,k in checks)
        return test+hit+save+miss
    for first,second in [(1449,1457),(1630,1638)]:
        a=labels[f'wr_pk_loop_{first}']
        b=labels[f'wr_pk_loop_{second}']
        start=a-17
        mid=b-7
        end=lines.index(f'IF NE JUMP {pc(b):#x};',b)+1
        assert lines[start+1]=='I2 = R1;' and lines[mid]=='R4 = DM(1, I3);'
        assert lines[end]=='R1 = DM(0x2ddf08);'
        table=code(start)+code(start+1)
        def output(offset):
            return ins('R0 = DM(0x2ddf18)')+ins(f'R12 = {offset:#x}')+ins('R0 = R12 + R0')+ins('I5 = R0')
        # Original first half shares a scale literal with the RING load.
        miss=table+output(80)+ins('R12 = 0x4b000000')+jump(pc(a-6))
        assert lines[a-6]=='R4 = DM(0x2ddee8);'
        install(start,guard([(ins('R0 = DM(0x2ddee8)'),52),(dm(0,2),53)],54,jump(pc(mid)),miss))
        miss=table+ins('R12 = DM(I2, M6)')*4+output(144)
        miss+=obj[offs[start+6]:offs[start+11]]+code(mid)+code(mid+1)+jump(pc(mid+2))
        assert lines[start+6]=='R4 = DM(8, I3);'
        install(mid,guard([(dm(0,1),55),(dm(0,2),56),(dm(0,8),57)],58,jump(pc(end)),miss))
        install(end,ins('R1 = DM(0x2ddf18)')+ins('R12 = 0x50')+jump(pc(end+2)))
    return bytes(out)

if __name__=='__main__':
    from voice_fixture import runner,step,sharcldr
    ref=(OUT/'clap/clap-section7.bin').read_bytes()
    candidate=build(ref)
    images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
    results={}
    for name in ('PI-SD','PI-RS','TRX-CY'):
        pair=[runner(mem,None,60,5,name) for mem in images]
        counts=[]
        for i in range(8):
            a,b=[step(r,i in (0,5),{}) for r in pair]
            counts.append([a[0],b[0]])
            assert a[2]==b[2] and a[4]==b[4],(name,i,a[2][:3],b[2][:3])
            diff=[j for j,(x,y) in enumerate(zip(a[3],b[3])) if x!=y]
            assert all((32<=j<52 if name=='TRX-CY' else 20<=j<59) for j in diff),(name,i,diff)
        results[name]=counts
        print(name,counts,flush=True)
    (OUT/'drum-fast-section7.bin').write_bytes(candidate)
    (OUT/'drum-fast.json').write_text(json.dumps(results,indent=2))
