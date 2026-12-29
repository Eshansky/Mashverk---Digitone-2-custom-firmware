"""ColdFire page definitions and a versioned MOD + Pulse sound lane."""
import struct
from pathlib import Path
pulse=[('SPD','Pulse Speed',109,0,7,5),('LEN','Pulse Length',110,1,16,16),
       ('ATK','Pulse Attack',111,0,127,0),('REL','Pulse Release',112,0,127,5),
       ('GATE','Gate Length',113,0,127,127),('LVL','Step Level',114,1,8,8),
       ('RSET','Pulse Reset',115,0,1,1),('DEP','Pulse Depth',116,0,127,0)]
import peq70
eq_labels=('GAIN1','GAIN2','GAIN3','Q3','FRQ1','FRQ2','FRQ3','Q2')
eq_names=('Low Shelf Gain','Mid Gain','High Gain','High Q','Low Shelf Frequency','Mid Frequency','High Frequency','Mid Q')
equalizer=[(l,n,k,0,127,v) for l,n,k,v in zip(eq_labels,eq_names,peq70.slots,peq70.defaults)]
def extend(t,edit):
 # Pack the project's 3x5 glyphs for short hints on the Pulse Gate page.
 import json
 glyphs=json.loads(Path('src/dnfw/font3x5.json').read_text())['glyphs']
 with (t/'times.h').open('a') as f:
  for name,label in [('yes','YES'),('edit','EDIT'),('fn','FN'),('rot','ROTATE'),('no','NO'),('exit','EXIT')]:
   f.write('static const unsigned short tiny_'+name+'[]={'+','.join(str(int(''.join(glyphs[x]),2)) for x in label)+',0};\n')
 peq70.panel(t)
 edit(t/'ext.h','EXT_PARAMS 8','EXT_PARAMS 20')
 edit(t/'ext.h','EXT_SHIFT  8','EXT_SHIFT  12')
 # Keep copies proportional to populated buckets, even in a full project.
 x=t/'ext.c'
 edit(x,'u32 ext_key[EXT_SLOTS];','static u8 occupied69[EXT_SLOTS/32];\nu32 ext_key[EXT_SLOTS];')
 edit(x,'    ext_live--;','    occupied69[i>>5]--;\n    ext_live--;')
 edit(x,'        ext_key[i] = ext_key[j];','        occupied69[j>>5]--;occupied69[i>>5]++;\n        ext_key[i] = ext_key[j];')
 edit(x,'    ext_live++;','    occupied69[i>>5]++;\n    ext_live++;')
 edit(x,'        u32 key = ext_key[i];','        if(!occupied69[i>>5]){i|=31;continue;}\n        u32 key = ext_key[i];')
 edit(t/'slots.h','LFO4_LAST   108','LFO4_LAST   116')
 edit(t/'slots.h','LFO4_SLOT0 == EXT_PARAMS','LFO4_SLOT0 + 4 == EXT_PARAMS')
 edit(t/'init.c','k < EXT_PARAMS','k < 8')
 edit(t/'pagehooks.S','    cmp.l   #LFO4_PAGE,%d0','''    cmp.l   #38,%d0
    bne.s 1f
    move.l #pulse_record,%d0
    tst.l  pulse_editor_view
    beq.s  2f
    move.l #pulse_edit_record,%d0
2:
    rts
1:  cmp.l   #LFO4_PAGE,%d0''')
 for fn in ('getter.c','setter.c','store.c'):
  p=t/fn
  inc='#include "ext.h"' if fn=='store.c' else '#include "slots.h"'
  edit(p,inc,inc+'\n#include "pulse70.h"')
 edit(t/'getter.c','value = (short)ext_get(sound, slot - LFO4_SLOT0);','value = (short)pulse_read(sound,slot);')
 edit(t/'setter.c','    ext_set(sound, slot - LFO4_SLOT0, (u16)value);','''    if(slot==110 && pulse_cursor>=(value>>8))pulse_cursor=(value>>8)?(value>>8)-1:0;
    if(slot==114)pulse_set(sound,value);
    else ext_set(sound,slot-LFO4_SLOT0,(u16)value);''')
 with (t/'setter.c').open('a') as f:
  f.write("""
/* Only rotate LEN active nibbles. A muted step still carries its level.
   Prepare all four words before writing and notify the mirror once. */
void pulse_rotate(u32 sound,u32 holder,int right){
    u32 len=pulse_len(sound);
    if(len<2)return;
    u16 old[4],next[4];
    for(u32 j=0;j<4;j++)old[j]=next[j]=ext_get(sound,16+j);
    for(u32 i=0;i<len;i++){
        u32 from=right?(i?i-1:len-1):(i+1==len?0:i+1);
        u32 value=(old[from>>2]>>((from&3)*4))&15;
        u32 shift=(i&3)*4;
        next[i>>2]=(next[i>>2]&~(15u<<shift))|(value<<shift);
    }
    int changed=0;
    for(u32 j=0;j<4;j++)if(old[j]!=next[j]){
        ext_set(sound,16+j,next[j]);
        changed=1;
    }
    if(changed)announce(sound,holder);
}
void pulse_enable(u32 sound,u32 holder,u32 on){
    u32 k=pulse_index(sound);
    if(pulse_change(sound,k,(pulse_step(sound,k)&7)|(on?8:0)))announce(sound,holder);
}
""")
 p=t/'store.c'
 s=p.read_text()
 assert s.count('k < EXT_PARAMS; k++) {')==2
 p.write_text(s.replace('k < EXT_PARAMS; k++) {','k < 8; k++) {'))
 edit(p,'    if (!any ||','    pulse_unpack(value,s);\n    if (!any ||')
 edit(p,'    if (v && is_default(v))','    u16 packed[8];\n    if(v && !is_default(v))v=pulse_pack(packed,v,s);\n    else')
 edit(t/'widget.c','    if (entry == 332)','    if (entry>=333 && entry<=348) return DN2_COMPANION+DN2_COMPANION_STRIDE*((entry==333||entry==334||(entry>=338&&entry<=339))?74:40);\n    if (entry == 332)')
 with (t/'times.h').open('a') as f:
  f.write('static const unsigned short slew69[]={'+','.join(str(round(32768/(4+0.026*i*i))) for i in range(128))+'};\n')
def rows(r,base):
 # A formatter and popup string follow each 60-byte row at a bias of eight bytes.
 tail=bytearray(r[332*60+8:])
 del r[332*60+8:]
 def string(text):
  a=base+len(tail)+8
  tail.extend(text.encode()+b'\0')
  return a
 for j,(short,name,slot,lo,hi,init) in enumerate(pulse+equalizer):
  a=(332+j)*60
  r.extend(r[39*60+8:40*60+8])
  for k,v in [(8,15 if j<8 else 13),(12,slot),(16,lo<<8),(20,hi<<8),(24,init<<8),
              (32,0xffffffff),(36,0xffffffff),(40,0xffffffff),(44,0 if j<8 else 0x1e00),
              (48,string(name)),(52,string('FX' if j<8 else 'FLTR')),(56,string(short))]:
   struct.pack_into('>I',r,a+k,v)
 assert len(r)==348*60+8
 r.extend(tail)
def patch(main,code,base):
 # Track FX uses ParameterPageView. Follow the actual constructor chain
 # from the page list, and leave FxPageView (the send FX view) alone.
 for site,target in [(0x4006150a,0x4019fd26),(0x4019fd82,0x40065bbc)]:
  assert struct.unpack_from('>HI',main,site-base)==(0x4eb9,target)
 assert struct.unpack_from('>I',main,0x40065c26-base)[0]==0x401e1038
 assert struct.unpack_from('>I',main,0x401e2228-base)[0]==0x4006f5e4
 for va,old,new in [(0x400614ee,0x401e0054,code['fx_pages']),(0x401e1040,0x4006787c,code['fx70_button']),(0x401e1048,0x40065a0c,code['fx69_draw']),(0x401e10f4,0x40063f24,code['fx74_knob']),(0x401e20c4,0x4006ef2a,code['eq69_draw'])]:
  assert struct.unpack_from('>I',main,va-base)[0]==old
  struct.pack_into('>I',main,va-base,new)
 j=0x400614e2-base
 assert main[j:j+2]==b'\x72\x01'
 main[j+1]=2

