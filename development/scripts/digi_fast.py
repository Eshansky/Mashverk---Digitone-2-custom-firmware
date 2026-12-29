"""Offline v1.09 DPRO-DDRW and DPRO-DENS after the FM kernels."""
from fm_fast import OUT,lines,labels,code,ins,pc,dsp,bootstream,jump,hashlib,json,alu,sat,literal,top,bottom

def build(ref):
    if hashlib.sha256(ref).hexdigest()!='11946d95d0a9af96c30e11ef44690b85269557799f84403683c60cbb2dfda878':
        raise ValueError('Expected fm-fast-section7.bin')
    out=bytearray(ref)
    for n in (1886,1865,1868,2178):
        i=labels[f'wr_pk_loop_{n}']
        j=lines.index(f'IF NE JUMP {pc(i):#x};',i)
        def c(*ks): return b''.join(code(i+k) for k in ks)
        def reg(k,r): return bytes([(c(k)[0]&240)+r])+c(k)[1:]
        start=i-2
        tail=b''
        if n==1886:
            # DENS. The two tables, levels and limits are fixed for 37 reads.
            setup=c(-2,0)+reg(1,5)+reg(7,8)+reg(16,9)+reg(30,10)+reg(32,11)
            setup+=c(13)+reg(20,13)+reg(35,15)+reg(37,14)
            body=bytes.fromhex('84011502')+literal(4,'0x1')+bytes.fromhex('14c0')
            body+=c(6)+bytes.fromhex('38c0')+c(10,11,12,14,15)+bytes.fromhex('39c0')
            # Only the low byte of R6 survives its 24-bit shift.
            body+=c(19,21,23)+bytes.fromhex('7dcc')+c(25,26,27,29)
            body+=alu('mul',4,4,10)+alu('mul',6,6,11)+c(34)+sat(4)+c(39)
            tail=c(5,42)
        elif n==1865:
            # DDRW. R3 is scratch once the second address is in I1.
            start=i-1
            setup=c(-1,16)
            body=c(0)+reg(1,3)+bytes.fromhex('83c0')+c(*range(3,14))
            body+=alu('min',2,7,1)+c(*range(17,23),24)+reg(25,3)+bytes.fromhex('43cf')
            body+=c(27)+reg(28,3)+bytes.fromhex('43cc')+c(30)+reg(31,3)+bytes.fromhex('8d0143a4')+c(33,34,36,37)
        elif n==1868:
            # Keep the crossfade and its increment in F3 and F4 across the mix.
            setup=c(-2,3,5)+reg(8,5)+reg(11,6)+reg(13,15)+reg(15,14)
            body=c(0,1,2,4,6)+bytes.fromhex('15cf')+c(10)+bytes.fromhex('16cf')+sat(1)+c(17)
            tail=c(7,20)
        else:
            # Five original taps. I5 already post-increments. Update the caller's
            # output pointer once after 16 writes. R1 holds the conversion scale.
            setup=c(-2,-1,68)+reg(1,1)
            body=c(0)+bytes.fromhex('8d0121a3')+c(*range(3,8))
            def skip(k,payload):
                target=pc(start)+(len(setup)+len(body)+6+len(payload))//2
                return c(k)[:2]+jump(target)[2:]+payload
            body+=skip(8,c(9))
            body+=c(10,11,12)+bytes.fromhex('8d0141a5')+c(*range(15,22))+bytes.fromhex('57c0')
            body+=c(*range(24,68),69,70)
            body+=skip(71,c(72,73))
            body+=c(74,77)
            tail=ins('R12 = 0x40')+c(76)
        at=dsp.l2_sw_to_load(pc(start))
        size=2*(pc(j+1)-pc(start))
        branch=code(j)[:2]+jump(pc(start)+len(setup)//2)[2:]
        fragment=setup+body+ins('R15 = R15 - 1' if n==2178 else 'R0 = R0 - 1')+branch+tail
        if len(fragment)<size: fragment+=jump(pc(j+1))
        assert len(fragment)<=size,(n,len(fragment),size)
        old=bootstream.read_span(out,at,size)
        original=b''.join(code(k) for k in range(start,j+1))
        if n in (1886,1868):
            key='dens_wave' if n==1886 else 'ddrw_mix'
            old_entry=json.loads((OUT/'instrument.json').read_text())['loops'][key]['entry']
            original=jump(old_entry)+original[6:]
        assert old==original,n
        bootstream.write_span(out,at,fragment.ljust(size,b'\0'))
    return bytes(out)
if __name__=='__main__':
    from voice_fixture import runner,step,MN,sharcldr
    ref=(OUT/'fm-fast-section7.bin').read_bytes()
    candidate=build(ref)
    images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
    results={}
    for name in ('DPRO-DENS','DPRO-DDRW'):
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
    (OUT/'digi-fast.json').write_text(json.dumps(results,indent=2))
    (OUT/'digi-fast-section7.bin').write_bytes(candidate)
