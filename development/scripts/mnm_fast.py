"""Offline v1.09 Monomachine optimizations, applied after drum_fast."""
from drum_fast import OUT,lines,labels,code,ins,pc,idx,dsp,bootstream,jump,hashlib,json
def alu(op,d,a,b):
    # SHARC extended single compute, register operands.
    kind={'mul':(0x93,0),'sub':(0x88,2),'min':(0x8e,1),'max':(0x8e,2)}
    opcode,fn=kind[op]
    return bytes([opcode,1,16*a+b,16*fn+d])

def replace(out,start,end,fragment):
    at=dsp.l2_sw_to_load(pc(start))
    size=2*(pc(end)-pc(start))
    assert len(fragment)<=size
    assert bootstream.read_span(out,at,size)==b''.join(map(code,range(start,end)))
    bootstream.write_span(out,at,fragment.ljust(size,b'\0'))

def dec(out):
    start=labels['wr_pk_sub_mnm_dec']
    first=labels['wr_pk_loop_2174']
    inner=labels['wr_pk_loop_2176']
    end=labels['wr_pk_sub_recip']
    # Both callers (WAVE, SID) set 10-inner to 8. Keep the original
    # coefficient order. R3 holds zero and R12 holds -1 throughout.
    assert [lines[j-1] for j,t in enumerate(lines) if t=='DM(0x2e5d4c) = R13;']==['R13 = 0x8;']*2
    buf=b''.join(map(code,range(start,first)))+ins('R3 = 0x0')+ins('R12 = -0x40800000')
    dest={}
    skip=set()
    src=None
    for i in range(first,end):
        if i in skip: continue
        t=lines[i]
        if i in (first,inner): dest[i]=pc(start)+len(buf)//2
        if t=='R14 = DM(0x2e5d4c);':
            buf+=ins('R0 = 0x2')
        if inner-5<=i<inner: continue
        if t in ('R12 = -0x40800000;', 'R13 = 0x0;'): continue
        if t.startswith('F3 = PASS'):
            src=int(t.split(' F')[-1][:-1])
            continue
        if t.endswith('= F4 * F3;'):
            buf+=alu('mul',int(t.split()[0][1:]),4,src)
        elif t.endswith('= PASS F3;'):
            buf+=bytes([0x8a,1,src*16,16+int(t.split()[0][1:])])
        elif t in ('F1 = F13 - F1;','F2 = F13 - F2;'):
            r=int(t[1])
            buf+=alu('sub',r,3,r)
        elif t.startswith('F14 = PASS'):
            # Clamp the old accumulator immediately, before it is reused.
            r=int(lines[i+4].split()[0][1:])
            assert lines[i+4:i+8]==[f'F{r} = PASS F14;',f'F{r} = MIN(F{r}, F15);',
                                     'R12 = -0x40800000;',f'F{r} = MAX(F{r}, F12);']
            skip.update(range(i+4,i+8))
            buf+=alu('min',r,int(t[-2]),15)+alu('max',r,r,12)
        elif t.startswith(('F7 = PASS F1;', 'F10 = PASS F2;', 'F10 = PASS F1;')):
            buf+=alu('min',int(t.split()[0][1:]),int(t[-2]),15)
        elif lines[i-1] in ('F7 = PASS F1;', 'F10 = PASS F2;', 'F10 = PASS F1;'):
            continue
        elif t.startswith('IF NE JUMP'):
            buf+=code(i)[:2]+jump(dest[idx(int(t.split()[-1][:-1],16))])[2:]
        else:
            assert 'JUMP' not in t or 'M14' in t
            buf+=code(i)
    replace(out,start,end,buf)

def wave(out):
    i=labels['wr_pk_loop_1841']
    def c(n): return code(i+n)
    def reg(n,r): return bytes([(c(n)[0]&240)+r])+c(n)[1:]
    def add(d,a,b): return bytes([128,1,16*a+b,16+d])
    base=pc(i-2)
    buf=c(-2)+c(0)+reg(2,3)+reg(18,5)+c(7)+add(6,6,6)
    buf+=reg(29,10)+reg(31,11)+reg(42,12)+reg(45,13)+reg(37,14)+reg(39,15)
    top=base+len(buf)//2
    # j = index+1. Original compares floor(j/2) with the half-window
    # then restores the parity bit. Compare j with twice that threshold.
    buf+=c(1)+add(4,2,3)+c(8)
    wrap=bytes.fromhex('870f00fe')+add(4,7,4)  # -512
    buf+=c(9)[:2]+jump(base+(len(buf)+6+len(wrap))//2)[2:]+wrap
    for shift,load in [(19,23),(24,28)]:
        buf+=c(shift)+add(7,5,7)+c(22)+c(load)
    buf+=bytes.fromhex('84011a07 8d017ba7') # mask R1 by R10, FLOAT R7 BY R11
    buf+=b''.join(c(n) for n in range(33,37))
    buf+=alu('min',8,8,14)+alu('max',8,8,15)+c(41)
    buf+=add(1,12,1)+bytes.fromhex('1dc3') # COMP(R1, R13)
    wrap=reg(48,7)+add(1,7,1)
    buf+=c(47)[:2]+jump(base+(len(buf)+6+len(wrap))//2)[2:]+wrap
    buf+=c(52)+c(54)[:2]+jump(top)[2:]+c(50)+c(53)+jump(pc(i+55))
    replace(out,i-2,i+55,buf)

def build(ref):
    assert hashlib.sha256(ref).hexdigest()=='87765531798742ec7fdcdee0a3b9bf224b3c80519aaf3ba53852e8426116309b'
    out=bytearray(ref)
    dec(out)
    wave(out)
    return bytes(out)

if __name__=='__main__':
    from voice_fixture import runner,step,MN,sharcldr
    ref=(OUT/'drum-fast-section7.bin').read_bytes()
    candidate=build(ref)
    images=[sharcldr.LoadedMemory.from_stream(x) for x in (ref,candidate)]
    results={}
    for name in ('DPRO-WAVE','SID 6581'):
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
    (OUT/'mnm-fast.json').write_text(json.dumps(results,indent=2))
    (OUT/'mnm-fast-section7.bin').write_bytes(candidate)
