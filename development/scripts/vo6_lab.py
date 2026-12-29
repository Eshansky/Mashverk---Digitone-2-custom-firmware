"""Offline v1.09 experiment: group four consecutive VO-6 samples per R0 iteration."""
import json, struct, hashlib
from pathlib import Path
from synth_lab import dsp, bootstream

ASM = Path('csrc/waverider/sharc/perc.asm')
LOOPS = {'ramp':0xbef45a, 'series':0xbf1555, 'parallel':0xbf159e}

def jump(target):
    return struct.pack('<HHH',0x063e,target>>16,target&65535)

DPRO = {'ddrw_mix':0xbee39d,'ddrw_out':0xbee3db,'dens_wave':0xbee600,'dens_out':0xbee6c4}

def optimize(stream, dpro=False):
    # Reuse the pinned release's instructions; no assembler or OS installer needed.
    if hashlib.sha256(stream).hexdigest() != '97899cdd9229ce0486645571ab63c7c042c0a274e343968e147b1015e4dfadc2':
        raise ValueError('Expected the v1.09 synth-only lab image')
    out = bytearray(stream)
    obj = dsp.objects()['perc']
    offs = json.loads(ASM.with_suffix('.json').read_text())['instruction_offsets']+[len(obj)]
    lines = [t for line in ASM.read_text().splitlines()
             if (t:=line.split('//')[0].strip()) and not t.startswith('.') and not t.endswith(':')]
    assert len(offs)==len(lines)+1
    def code(i):
        return obj[offs[i]:offs[i+1]]
    def pc(i):
        return dsp.PERC_SW+offs[i]//2
    def write(addr,b):
        bootstream.write_span(out,dsp.l2_sw_to_load(addr),b)
    cursor = pc(-1)+32
    base = cursor
    payload = bytearray()
    info = {}
    for name,top in (LOOPS | (DPRO if dpro else {})).items():
        i = offs.index(2*(top-dsp.PERC_SW))
        j = lines.index(f'IF NE JUMP {top:#x};',i)
        count,group = (37,1) if name=='dens_wave' else (16,4)
        assert lines[i-2]==f'R0 = {count:#x};' and lines[i-1]==lines[j-1]
        assert lines[j-2]=='R0 = R0 - 1;' and lines[j-3].startswith('R0 = DM(')
        body = lines[i:j-3]
        assert not any('R0 ' in x or 'F0 ' in x or 'JUMP' in x for x in body)
        # R0 is private here. Leave the scratch counter at its original final value.
        init = code(lines.index(f'R0 = {count//group:#x};'))
        loop = cursor+len(init)//2
        branch = code(j)[:2]+jump(loop)[2:]
        fragment = (init+obj[offs[i]:offs[j-3]]*group+code(j-2)+branch+
                    code(j-1)+jump(pc(j+1)))
        assert (cursor-dsp.PERC_SW)*2+len(fragment)+64 <= dsp.PERC_L2_SPAN
        assert not any(bootstream.read_span(stream,dsp.l2_sw_to_load(cursor),len(fragment)))
        write(pc(i-2),jump(cursor))
        payload.extend(fragment)
        info[name]=dict(group=group,body=len(body),bytes=len(fragment),pc=hex(cursor))
        cursor+=len(fragment)//2
    payload.extend(bytes(-len(payload)%4))
    extra = bootstream.block(dsp.l2_sw_to_load(base),bytes(payload))
    return bootstream.insert_before_final(bytes(out),extra),info

if __name__=='__main__':
    from synth_lab import OUT
    stream=(OUT/'synth-section7.bin').read_bytes()
    result,info=optimize(stream)
    print(info)
    (OUT/'vo6-section7.bin').write_bytes(result)
    combined,details=optimize(stream,dpro=True)
    (OUT/'engines-section7.bin').write_bytes(combined)
    (OUT/'engine-loops.json').write_text(json.dumps(details,indent=2)+'\n')
