from pathlib import Path
"""Sixth SYN page. Aliases use the low byte, MOD sees the original record only."""
from op4_layout import *
from dnfw.waverider import coldfire as cf
from dnfw.patch.assemble import assemble
import struct

def getter(b,stock):
 # ParameterSet getters have saved d2,a2 before this jsr. Argument 2 at sp+20.
 ch=b['machines_chunk']
 addr=ch['load']+len(ch['code'])
 src="""    movea.l %d0,%a0
    mvs.w %a0@(20,%d2:l:2),%d0
    mvs.b %a0@(222),%d1
    cmpi.l #6,%d1
    bne.w done
    move.l %sp@(20),%d1
"""
 for rid in extra_ids:
  src+=f'    cmpi.l #{rid},%d1\n    beq.w extra\n'
 for slot in extra_slots:
  src+=f'    cmpi.l #{slot},%d2\n    beq.w coarse\n'
 src+='''    rts
coarse:
    andi.l #0x7f00,%d0
    rts
extra:
    cmpi.l #217,%d1
    bcs.s wave
    eori.l #64,%d0
wave:
    andi.l #127,%d0
    lsl.l #8,%d0
done:
    rts
'''
 ch['code']+=assemble(src,base=addr)
 assert addr%2==0 and ch['load']+len(ch['code'])<=cf.MCHUNK_END
 for va in (0x40037192,0x4003725e):
  orig=bytes.fromhex('204071702a14')
  assert stock[va-cf.BASE:va-cf.BASE+6]==orig
  b['edits'].append(cf.Edit(va,orig,b'\x4e\xb9'+struct.pack('>I',addr),'OP4 split SYN value'))
 return b

def inject(root,once):
 f=root/'sampler/fmt.c'
 a='int smp_quant(u8 *s, int slot, int value, u32 id)\n{'
 f.write_text(once(f.read_text(),a,Path('scripts/snap55.inc').read_text()+Path('../benchmarks/op4/icons113a/accel65.inc').read_text()+a+'\n'+Path('../benchmarks/op4/icons113a/west_quant.inc').read_text()+Path('scripts/cz17_quant.inc').read_text()+Path('scripts/chip_quant.inc').read_text()+Path('scripts/op4_quant.inc').read_text()))
 f=root/'sampler/rec.c'
 f.write_text('unsigned int op_event __attribute__((section(".data")))=0;\n'+once(f.read_text(),'smp_knob_code = (int)code;', 'smp_knob_code = (int)code; op_event++;'))
 f=root/'sampler/link.c'
 s=once(f.read_text(),'void smp_lfo_fix(void)','''
static const u8 op_slots[8]={'''+','.join(map(str,extra_slots))+'''};
void op_pre_lfo(void){
    for(u32 b=0;b<16;b++){
        u8 *snd=VOICE_SOUND(b);
        if(snd && snd[SOUND_TYPE]==6)
            for(int i=0;i<8;i++) *MIRROR_CELL(b,op_slots[i]) &= 0xff00u;
    }
}
void smp_lfo_fix(void)''')
 a,b=s.split('void smp_lfo_fix(void)')
 f.write_text(a+'void smp_lfo_fix(void)'+once(b,'        if (!snd ||','''        if(snd && snd[SOUND_TYPE]==6){
            for(int i=0;i<8;i++){
                u32 slot=op_slots[i];
                volatile u16 *cell=MIRROR_CELL(b,slot);
                *cell=(*cell&0xff00u)|(snd[21+2*slot]&127u);
            }
            continue;
        }
        if (!snd ||'''))
 f=root/'sampler/hooks.S'
 f.write_text(once(f.read_text(),'        jsr     0x40137726','        jsr     op_pre_lfo\n        jsr     0x40137726'))
