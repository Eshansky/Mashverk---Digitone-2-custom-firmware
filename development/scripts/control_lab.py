"""Offline ColdFire comparison. Run real mod code, stub three factory functions."""
from pathlib import Path
import struct,json,hashlib
from dnfw.sampler.machines import TDM_TAG,POS_MAGIC,LINK_SEED,POS_NONE
import unicorn as u
from unicorn import m68k_const as reg
from dnfw.mods import platform
from dnfw.mods.waverider import SPEC
from dnfw.waverider import coldfire as cf
OUT=Path('../benchmarks')
layout=SPEC['layout']
cbase=SPEC['c_chunk']['load']
def word(x):return struct.pack('>I',x)
def jump(x):return bytes.fromhex('4ef9')+word(x)
def parts(section):
    os,chunks=platform.split(section)
    idx,c=next((i,platform.area.CodeChunk.unpack(b)) for i,(tag,b) in enumerate(chunks)
               if tag==platform.area.CODE and b[:4]==word(cbase))
    return os,chunks,idx,c

def slim(section):
    os,chunks,idx,c=parts(section)
    code=bytearray(c.image)
    assert c.image.startswith(bytes.fromhex(SPEC['c_chunk']['code']))
    base=bytearray(os)
    for site,name in [(cf.LFO_APPLY_SITE,'smp_lfo_hook'),(cf.MODAPPLY_SITE,'smp_mod_apply'),(cf.MUTE_SITE,'ms_frame')]:
        off=site-cf.BASE
        assert base[off:off+6]==bytes.fromhex('4eb9')+word(layout[name])
    off=cf.LFO_APPLY_SITE-cf.BASE
    base[off:off+6]=cf.LFO_APPLY_STOCK
    # Push mirror argument, call factory modulation, pop, tail-call PERFORM.
    mod=bytes.fromhex('2f2f0004')+cf.MODAPPLY_STOCK+bytes.fromhex('588f')+jump(layout['pf_apply'])
    # Push n, src, dst from the shifting stack. Keep tuning after stock frame copy.
    copy=bytes.fromhex('2f2f000c')*3+bytes.fromhex(cf.MUTE_STOCK)+bytes.fromhex('4fef000c4879')+word(0x80005e60)+bytes.fromhex('4eb9')+word(layout['tn_retune'])+bytes.fromhex('588f4e75')
    for key,payload in [('smp_mod_apply',mod),('ms_frame',copy)]:
        off=layout[key]-cbase
        assert off>0 and off+len(payload)<len(code)
        code[off:off+len(payload)]=payload
    # No playback cursor in the sampler-free profile. Preserve TDM integrity and guard.
    off=layout['smp_pos_in']-cbase
    code[off:off+2]=bytes.fromhex('4e75')
    chunks[idx]=(platform.area.CODE,platform.area.CodeChunk(c.load,bytes(code),c.bss,c.init).pack())
    return platform.join(bytes(base),chunks)

SITES={'mod':cf.MODAPPLY_SITE,'lfo':cf.LFO_APPLY_SITE,'copy':cf.MUTE_SITE}
STUB={0x400db22c:1,0x40137726:7,0x40134490:3}
STACK=0x465f0000
STOP=0x465ff000
def measure(section,voices):
    os,_,_,chunk=parts(section)
    cpu=u.Uc(u.UC_ARCH_M68K,u.UC_MODE_BIG_ENDIAN)
    cpu.ctl_set_cpu_model(reg.UC_CPU_M68K_CFV4E)
    cpu.mem_map(0x40000000,0x8000000)
    cpu.mem_map(0x80000000,0x40000)
    cpu.mem_write(cbase,chunk.image)
    for addr in STUB:cpu.mem_write(addr,bytes.fromhex('4e75'))
    for i in range(voices):
        snd=0x45000000+i*512
        cpu.mem_write(0x800052a8+4*i,word(snd))
        cpu.mem_write(snd+222,bytes([i%4]))
        cpu.mem_write(0x80005308+4*i,word(i))
    cpu.mem_map(0x4e6d0000,0x20000)
    cpu.reg_write(reg.UC_M68K_REG_A6,STACK+4096)
    calls=[]; pc=[]
    def visit(cpu,addr,size,_):
        pc.append(addr)
        if addr in STUB or addr in (layout['tn_retune'],layout['pf_apply']):
            n=STUB.get(addr,int(addr==layout['tn_retune']))
            sp=cpu.reg_read(reg.UC_M68K_REG_A7)
            calls.append((addr,bytes(cpu.mem_read(sp+4,4*n))))
    cpu.hook_add(u.UC_HOOK_CODE,visit)
    def call(site,args):
        calls.clear();pc.clear()
        cpu.reg_write(reg.UC_M68K_REG_SR,0x2000)
        cpu.reg_write(reg.UC_M68K_REG_A7,STACK)
        cpu.mem_write(STACK,word(STOP)+b''.join(map(word,args)))
        addr=int.from_bytes(os[site-cf.BASE+2:site-cf.BASE+6],'big')
        try:cpu.emu_start(addr,STOP,timeout=2000000,count=100000)
        except u.UcError:
            print('last PCs',list(map(hex,pc[-8:])))
            raise
        assert cpu.reg_read(reg.UC_M68K_REG_PC)==STOP and cpu.reg_read(reg.UC_M68K_REG_A7)==STACK+4
        return len(pc)-1,list(calls)
    results={}
    for frame,playing,step in [('warm',0,0),('stop',0,0),('play',1,0),('steady',1,0),('step',1,1)]:
        cpu.mem_write(0x42c5a918,word(playing))
        cpu.mem_write(0x42c5a984,bytes([step])*16)
        results[frame]=[call(site,args) for site,args in zip(SITES.values(),[[0x800068e4],list(range(1,8)),[0x80005e60,0x800068e4,32]])]
    for key,valid in [('bad_crc',False),('idle_packet',True),('repeat_packet',True)]:
        v=[POS_MAGIC]+[POS_NONE]*16+[0,555]+[0]*44
        v.append(((sum(v)+LINK_SEED)&65535)^int(not valid))
        for i,value in enumerate(v):
            cpu.mem_write(0x4e6df100+4*(16*(i//2)+14+(i%2)),word(TDM_TAG<<16|value))
        results[key]=[call(cf.TDM_SITE,[])]
        peak=int.from_bytes(cpu.mem_read(layout['smp_load_peak'],4),'big')
        assert peak==(555 if valid else 0),peak
    return results

if __name__=='__main__':
    original=(OUT/'instrument-section3.bin').read_bytes()
    assert hashlib.sha256(original).hexdigest()=='9096219a570c4b9cba494ab2924d49fa6676e1872e34f9033c142a575bbfb0d9'
    fast=slim(original)
    rows={}
    for voices in [0,4,16]:
        a,b=[measure(s,voices) for s in (original,fast)]
        for key in a:
            assert [v[1] for v in a[key]]==[v[1] for v in b[key]],key
            x,y=[[v[0] for v in src[key]] for src in (a,b)]
            rows[f'{voices}_{key}']=dict(before=x,after=y,saved=sum(x)-sum(y))
    print(rows)
    (OUT/'control.json').write_text(json.dumps(rows,indent=2)+'\n')
    (OUT/'control-section3.bin').write_bytes(fast)
