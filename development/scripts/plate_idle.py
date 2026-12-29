"""LINK 1.09 offline experiment. Only bypass an empty tank before its first input."""
from drum_fast import OUT,bootstream,dsp,jump,ins,hashlib,json
from pathlib import Path
import struct
asm=Path('csrc/waverider/sharc/plate.asm')
obj=dsp.objects()['plate']
offs=json.loads(asm.with_suffix('.json').read_text())['instruction_offsets']+[len(obj)]
lines=[]; labels={}
for line in asm.read_text().splitlines():
    t=line.split('//')[0].strip()
    if t.endswith('.:'): labels[t[:-2]]=len(lines)
    elif t and not t.startswith('.'): lines.append(t)
assert len(lines)==len(offs)-1
def pc(i): return dsp.PLATE_SW+offs[i]//2
def code(i): return obj[offs[i]:offs[i+1]]
def seq(i,j): return obj[offs[i]:offs[j]]
def warm(state,poke):
    # Recreate the cleared startup state, including the last partial chunk.
    for a in range(dsp.PLATE_LINES_L2,dsp.PLATE_LINES_L2+dsp.PLATE_LINES_BYTES,4): poke(state,a,0)
    for a in range(dsp.PLATE_DDR,dsp.PLATE_DDR+0x100+0x11000*4,4): poke(state,a,0)
    poke(state,dsp.PLATE_DDR,0x4d564221)
    poke(state,dsp.PLATE_DDR+4,0x11000)

def build(image):
    if hashlib.sha256(image).hexdigest()!='384e8eeff5d952ad21a34497e6624e348cf12e3eaa93e77e95d4f7976d5878de':
        raise ValueError('Expected digi-fast-section7.bin')
    assert bootstream.read_span(image,dsp.PLATE_L2_LOAD,len(obj)+256)==obj+bytes(256)
    out=bytearray(image)
    # First unused word of the zero-initialized header. Once any input
    # arrives the ordinary path stays active until power down, even in silence.
    flag=dsp.PLATE_DDR+32
    assert bootstream.read_span(image,flag,4)==bytes(4)
    load=code(46)[:4]+struct.pack('<H',32)
    store=code(39)[:4]+struct.pack('<H',32)
    # digi_fast restored the in-place DDRW mixer. Its old unrolled
    # copy is unreachable and has actual bytes in the boot stream.
    slot=json.loads((OUT/'instrument.json').read_text())['loops']['ddrw_mix']
    start=slot['entry']
    assert start==12511065 and slot['size']==296
    assert bootstream.read_span(image,dsp.l2_sw_to_load(slot['original']-5),6)!=jump(start)
    entry=labels['wr_plt_loop_20']-2
    assert entry==294 and lines[280]=='R0 = -0x7ffa7888;'
    normal=seq(entry,entry+2)+jump(pc(entry+2))
    def ne(target): return code(735)[:2]+jump(target)[2:]
    assert lines[735].startswith('IF NE JUMP')
    # Preserve the phase and circular write position while all delay lines
    # are still zero. Reuse the stock startup output clear, both channels.
    quiet=seq(744,747)+ins('R12 = 0x20')+ins('R0 = R12 + R0')
    quiet+=ins('R12 = 0xffffff')+ins('R0 = R0 AND R12')+code(747)+jump(pc(76))
    scan=code(280)+ins('I1 = R0')+ins('R0 = 0x0')
    scan+=(ins('R1 = DM(I1, M6)')+ins('R0 = R0 OR R1'))*32
    scan+=ins('R12 = 0x7fffffff')+ins('R0 = R0 AND R12')+ins('R0 = PASS R0')
    head=load+ins('R0 = PASS R0')
    wake=start+(len(head)+12+len(scan)+len(quiet))//2
    data=head+ne(wake+len(store)//2)+scan+ne(wake)+quiet+store+normal
    assert len(data)<=256,len(data)
    bootstream.write_span(out,dsp.l2_sw_to_load(start),data)
    bootstream.write_span(out,dsp.l2_sw_to_load(pc(entry)),jump(start))
    return bytes(out)
