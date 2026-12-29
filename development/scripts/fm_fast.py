"""Offline v1.09 Monomachine FM operator and output kernels."""
from mnm_fast import OUT,lines,labels,code,ins,pc,idx,dsp,bootstream,jump,hashlib,json,alu

def literal(r,value):
    b=ins('R12 = '+value)
    return bytes([(b[0]&240)+r])+b[1:]

def add(d,a,b):
    return bytes([0x88,1,16*a+b,16+d])

def sat(d,hi=15,lo=14):
    return alu('min',d,d,hi)+alu('max',d,d,lo)

top='0x3f7ffffe'
bottom='-0x40800000'
table='-0x7dfa6e04'

def kernel(n):
    i=labels[f'wr_pk_loop_{n}']
    def seq(*ns): return b''.join(code(i+k) for k in ns)
    if n==2186:
        # Keep sine table, fraction mask and upper limit across iterations.
        setup=literal(12,table)+literal(2,'0x7ffff')+literal(15,top)
        base=seq(0,1,2,4,5,6,7)
        base+=bytes.fromhex('84013201')+literal(13,'-0x13')+bytes.fromhex('8d011da1')
        base+=seq(12)+alu('mul',14,14,1)+seq(14,15,16,17)+literal(14,bottom)+sat(1)
        # Alternate feedback and lowpass registers. Output uses the old lowpass.
        def op(lp,fb):
            b=alu('sub',1,1,lp)+seq(24)
            b+=alu('mul',fb,fb,8)+add(fb,fb,lp)+sat(fb)+bytes([0xb0+fb,0x9b])
            return base+b+add(fb,lp,1)
        return setup,op(5,6)+op(6,5),2
    if n==2188:
        setup=literal(12,table)+literal(15,top)+literal(14,bottom)
        # Emit the previous lowpass directly before advancing its state.
        return setup,seq(0,1,2,3,*range(5,12))+sat(1)+ins('DM(I5, M6) = F5')+seq(17,18,19),1
    if n==2193:
        # F11 is free after copying the odd input, until the final sum.
        setup=literal(12,top)+literal(15,bottom)
        b=seq(0,1,2,3)+sat(13,12,15)+seq(8,9,10,11,12)+sat(14,12,15)+seq(17)
        for k in (0,1):
            b+=alu('sub',11,13+k,5+k)+alu('mul',11,11,9+k)+add(5+k,11,3+k)
            b+=sat(5+k,12,15)+seq(25+8*k)
        b+=seq(34)+literal(13,'0x3e800000')+alu('mul',11,11,13)+seq(37)
        return setup,b,1
    assert n in (2191,2194)
    # Carrier keeps the sine base and high limit. The third input requires
    # a second saturation before the lowpass. Keep both in that order.
    setup=literal(12,table)+literal(15,top)
    b=seq(0,1,2,3,4)+literal(14,bottom)+sat(1)
    if n==2194: b+=seq(9,10,11)+sat(1)
    off=7 if n==2194 else 0
    def c(*ns): return seq(*(k+off for k in ns))
    b+=c(*range(9,16),17,18,19,20)
    b+=literal(13,'0x7ffff')+bytes.fromhex('84013d01')+literal(13,'-0x13')+bytes.fromhex('8d011da1')
    b+=c(25)+alu('mul',14,14,1)+c(27)
    b+=literal(13,'0x3e800000')+alu('mul',9,9,13)+c(30)
    b+=literal(13,'0x4e800000')+alu('mul',2,2,13)+c(33,34,35)
    return setup,b,1

def build(ref):
    if hashlib.sha256(ref).hexdigest()!='36a2dfa438d48e023dfeced199e3cf4f4769acf18b575dc61f345c29facf3d8a':
        raise ValueError('Expected mnm-fast-section7.bin')
    out=bytearray(ref)
    cursor=pc(labels['wr_pk_sub_vo6_tap'])
    limit=pc(labels['wr_pk_sub_fm_ramped'])
    def put(a,b):
        at=dsp.l2_sw_to_load(a)
        bootstream.write_span(out,at,b)
        assert bootstream.read_span(out,at,len(b))==b
    for n,group in [(2186,4),(2188,2),(2193,2),(2191,2),(2194,2)]:
        i=labels[f'wr_pk_loop_{n}']
        j=lines.index(f'IF NE JUMP {pc(i):#x};',i)
        setup,body,stride=kernel(n)
        count=16 if n==2193 else 32
        assert lines[i-1]==f'R0 = {count:#x};' and lines[j-1]=='R0 = R0 - 1;'
        setup+=ins(f'R0 = {count//group:#x}')
        branch=code(j)[:2]+jump(cursor+len(setup)//2)[2:]
        fragment=setup+body*(group//stride)+code(j-1)+branch+jump(pc(j+1))
        assert cursor+len(fragment)//2<=limit,(n,len(fragment),2*(limit-cursor))
        assert not any(bootstream.read_span(out,dsp.l2_sw_to_load(cursor),len(fragment)))
        assert bootstream.read_span(out,dsp.l2_sw_to_load(pc(i-1)),6)==(code(i-1)+code(i))[:6]
        put(pc(i-1),jump(cursor))
        put(cursor,fragment)
        cursor+=len(fragment)//2
    return bytes(out)
if __name__=='__main__':
    from voice_fixture import runner,step,MN,sharcldr
    ref=(OUT/'mnm-fast-section7.bin').read_bytes()
    candidate=build(ref)
    images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
    results={}
    for name in ('FM+PAR','FM+DYN','FM+STAT'):
        typ=MN.TYPES[list(MN.NAMES).index(name)]
        for note,knobs in [(60,MN.DEFAULTS[name]),(36,[15,95,0,127,0,20,70,64]),(84,[118,8,90,90,100,80,100,64])]:
            pair=[runner(m,knobs,note,typ) for m in images]
            rows=[]
            for i in range(7):
                a,b=[step(r,i in (0,5),{}) for r in pair]
                assert a[2:]==b[2:],(name,i,[j for j,(x,y) in enumerate(zip(a[3],b[3])) if x!=y])
                rows.append([a[0],b[0],sum(bool(x) for x in a[2])])
            results[f'{name}-{note}']=rows
            print(name,note,rows,flush=True)
    (OUT/'fm-fast.json').write_text(json.dumps(results,indent=2))
    (OUT/'fm-fast-section7.bin').write_bytes(candidate)
