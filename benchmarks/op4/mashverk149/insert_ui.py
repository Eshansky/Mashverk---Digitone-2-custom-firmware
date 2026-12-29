import struct,fx100
from tuning import steps

def setup(m,y):
 import pages69
 original=pages69.extend
 def extend(t,edit):
  original(t,edit)
  edit(t/'init.c','32512,0,256,0,0x7f7f','32512,0x2000,256,0,0x7f7f')
  edit(t/'pulse70.h','    if((v[6]&0xff80)==0xd600){','    if((v[6]&0xff80)==0xd600){v[13]=0;')
  edit(t/'pulse70.h','    if(code<127)return;', '    if(code<127){return;}v[13]=0;')

  def read(f):return (y/f).read_text()
  edit(t/'slots.h','LFO4_LAST   116','LFO4_LAST   127')
  edit(t/'slots.h','LFO4_SLOT0 + 4 == EXT_PARAMS','LFO4_SLOT0 - 7 == EXT_PARAMS')
  with (t/'ext.h').open('a') as f:f.write('\n#ifndef ADD100\n#define ADD100\n'+read('common100.inc')+'\n#endif\n')
  edit(t/'getter.c','    value = (short)pulse_read(sound,slot);','''    if(slot>=120){
        unsigned k=lane100(slot-120);
        value=(ext_get(sound,13)!=0x2000&&machine100(ext_get(sound,13))>=2)?(ext_get(sound,k)&127)<<8:0;
    }else if(slot>=117){
        u16 cfg=ext_get(sound,13);
        value=!(cfg&0x8000)?0:slot==117?(((int)(cfg&127)-63)*256):slot==118?((cfg&128)<<1):(cfg&0x7f00);
    }else value = (short)pulse_read(sound,slot);''')
  edit(t/'setter.c','    if(slot==110 &&', '''    if(slot>=109){
        u16 cfg=ext_get(sound,13);
        if(slot>=120){
            unsigned m=machine100(cfg),j=slot-120,k=lane100(j);
            if(m<2||m==5)return;
            int n=((short)value)>>8;
            if(n<0)n=0;
            unsigned top=limit100(m,j);
            if((unsigned)n>top)n=top;
            ext_set(sound,k,(ext_get(sound,k)&0xff00)|n);
            announce(sound,holder);
            return;
        }
        if(slot>=117){
            if(!(cfg&0x8000))return;
            int n=((short)value)>>8;
            if(slot==117){n+=63;if(n<0)n=0;if(n>126)n=126;cfg=(cfg&0xff80)|n;}
            if(slot==118)cfg=(cfg&0xff7f)|(n>0?128:0);
            if(slot==119)cfg=(cfg&0x80ff)|((n>0?n:0)<<8);
            ext_set(sound,13,cfg);
            announce(sound,holder);
            return;
        }
        if(cfg)return;
    }
    if(slot==110 &&''')
  with (t/'setter.c').open('a') as f:f.write(fx100.defs()+read('select.inc'))
  edit(t/'store.c','#include "pulse70.h"','#include "pulse70.h"\n'+read('store.inc'))
  edit(t/'store.c','    pulse_unpack(value,s);','    ins_unpack(value,s);')
  edit(t/'store.c','    ins_unpack(value,s);',"""    ins_unpack(value,s);
    /* On HW108 a dry gate could still be animated by a saved destination. */
    if((!any||value[6]==0x2300) && value[13]==0x2000){
        u32 dst=value[3]>>8;
        if(dst>=109&&dst<=116)value[13]=0;
        for(u32 j=0;j<3;j++){
            dst=((const u8*)live)[28+16*j];
            if(dst>=109&&dst<=116){
                if(!any){for(u32 k=0;k<8;k++)value[k]=ext_default[k];any=1;}
                value[13]=0;
            }
        }
    }""")
  edit(t/'store.c','v=pulse_pack(packed,v,s);','v=ins_pack(packed,v,s);')
  edit(t/'pagehooks.S','    move.l #pulse_record,%d0','''    tst.l shift_visible
    beq.s 3f
    move.l shift_page,%d0
    rts
3:  move.l #pulse_record,%d0''')
  edit(t/'fx70.inc','u32 fx74_knob(void *view,u32 i){',fx100.strings()+read('selector.inc')+'''
u32 fx74_knob(void *view,u32 i){
    if(i<8 && page69(view)==38){
        u32 h=0,snd=pulse_target(view,&h);
        int menu=menu_view==view;
        int shift=state97(view,snd);
        if(menu || !snd)return 0;
        if(shift)return ((const u32 *)shift_page)[i+2];
    }''')
  edit(t/'fx70.inc','    u32 key=event[3],flags=event[4];','    u32 key=event[3],flags=event[4];\n'+read('button.inc'))
  edit(t/'panels69.inc',"if(v>=100)*p++='1';","if(v<0){*p++='-';v=-v;} if(v>=100)*p++='1';")
  edit(t/'panels69.inc','void fx69_draw(void *view,void *c){', 'static const u16 shift_hz[]={'+','.join(map(str,steps))+'};\n'+read('artwork.inc')+read('phase119.inc')+read('draw.inc')+'''
void fx69_draw(void *view,void *c){
    if(page69(view)==38){
        u32 h=0,a=pulse_target(view,&h);
        if(state97(view,a)||menu_view){insdraw97(view,c,a);return;}
    }else{menu_view=0;shift_visible=0;}''')
  edit(t/'mod22.c','void env_tick(void){',read('send.inc')+'\n'+read('hits.inc')+'\nvoid env_tick(void){')
  edit(t/'mod22.c','        if(!ext_live)continue;', '        if(!ext_live){tx100[i].kind=0;continue;}')
  edit(t/'mod22.c','if(!v){pulses[i].gain','if(!v){tx100[i].kind=0;pulses[i].gain')
  edit(t/'mod22.c','        if(v[15])pulse_tick','''        if(v[13]==0x2000){pulses[i].gain=0;tx100[i].kind=0;continue;}
        if(machine100(v[13])<2)tx100[i].kind=0;
        if(v[13]&0x8000){
            *(u16 *)(FRAME+298+146*i)=v[13];
            pulses[i].gain=0;
        }else if(machine100(v[13])>=2){
            txfx100(i,v,a);pulses[i].gain=0;
        }else if(v[15])pulse_tick''')
  edit(t/'mod22.c','    int on=*(u16 *)(FRAME+34),off=*(u16 *)(FRAME+36);','    u32 twvoices=0; int on=*(u16 *)(FRAME+34),off=*(u16 *)(FRAME+36);')
  edit(t/'mod22.c','if(a && ((const u8 *)a)[222]==6)op4_page6(i,(const u8 *)a);','if(a && ((const u8 *)a)[222]==6)op4_page6(i,(const u8 *)a); else if(a && ((const u8 *)a)[222]==15)twvoices|=1u<<i;')
  edit(t/'mod22.c','    perform77();','    if(twvoices)twin_hits112(twvoices,(u32)on);\n    perform77();')
  edit(t/'eq70.inc','void eq69_draw(void *view,void *c){',read('flt123.inc')+'\nvoid eq69_draw(void *view,void *c){\n    if(flt123(view,c))return;')
  edit(t/'widget.c','    if (entry == 332)','    if(entry>=402 && entry<=409){static const u8 ids[]={150,154,151,152,157,150,153,158};return DN2_COMPANION+DN2_COMPANION_STRIDE*ids[entry-402];}\n    if(entry==410)return DN2_COMPANION+DN2_COMPANION_STRIDE*49;\n    if(entry>=350 && entry<=410)return DN2_COMPANION+DN2_COMPANION_STRIDE*((entry==389||entry==351||entry==365||entry==366)?74:40);\n    if (entry == 332)')
 pages69.extend=extend
 previous=pages69.patch
 def patch(main,code,base):
  previous(main,code,base)
  for a,v in [(0x401fcf20+65*4,4),(0x401fd0b0+4*4,65)]:
   assert struct.unpack_from('>I',main,a-base)[0]==0
   struct.pack_into('>I',main,a-base,v)
  for offset,expected,label in [(68,0x40067470,'turn98'),(140,0x40064ccc,'eligible98')]:
   at=0x401e1038+offset-base
   assert struct.unpack_from('>I',main,at)[0]==expected
   struct.pack_into('>I',main,at,code[label])
 pages69.patch=patch
 def records(r,label):
  end=349*60
  tail=bytearray(r[end+8:])
  del r[end+8:]
  def string(text):
   ptr=label+8+len(tail);tail.extend(text.encode()+b'\0');return ptr
  for idx,(name,short,low,high,ini) in enumerate([('Frequency Shift','SHFT',-63,63,20),('Shift Range','RNG',0,1,0),('Shift Mix','MIX',0,127,48)]+[(nm,lab,0,hi,val)for _,r0 in fx100.fx[:5] for nm,lab,hi,val in r0]):
   pos=end+idx*60
   r.extend(r[39*60+8:40*60+8])
   for k,v in [(8,15),(12,117+idx if idx<3 else 120+(idx-3)%8),(16,low<<8),(20,high<<8),(24,ini<<8),(32,-1),(36,-1),(40,-1),(44,0),(48,string(name)),(52,string('FX')),(56,string(short))]:struct.pack_into('>I',r,pos+k,v&0xffffffff)
  assert len(r)==392*60+8
  for group in fx100.filters:
   for name,short,slot,ini in group:
    pos=len(r)-8
    r.extend(r[39*60+8:40*60+8])
    for k,v in [(8,13),(12,slot),(16,0),(20,127<<8),(24,ini<<8),(32,-1),(36,-1),(40,-1),(44,0x1e00),(48,string(name)),(52,string('FLTR')),(56,string(short))]:
     struct.pack_into('>I',r,pos+k,v&0xffffffff)
  assert len(r)==401*60+8
  for j,(name,short,high,ini) in enumerate(fx100.fx[5][1]):
   pos=len(r)-8
   r.extend(r[39*60+8:40*60+8])
   for k,v in [(8,15),(12,120+j),(16,0),(20,high<<8),(24,ini<<8),(32,-1),(36,-1),(40,-1),(44,0),(48,string(name)),(52,string('FX')),(56,string(short))]:
    struct.pack_into('>I',r,pos+k,v&0xffffffff)
  assert len(r)==409*60+8
  pos=len(r)-8
  r.extend(r[39*60+8:40*60+8])
  for k,v in [(8,13),(12,65),(16,1<<8),(20,127<<8),(24,64<<8),(32,-1),(36,-1),(40,-1),(44,0x1e00),(48,string('Filter Spread')),(52,string('FLTR')),(56,string('SPRD'))]:
   struct.pack_into('>I',r,pos+k,v&0xffffffff)
  r.extend(tail)
  if len(r)%2:r.append(0)
 m.records97=records
 src=m.Path(m.__file__).read_text().replace('28+int(anlg)','89+int(anlg)').replace('348+int(anlg)','409+int(anlg)').replace('  append_record(r,label)','  append_record(r,label)\n  records97(r,label)').replace('cmp.l   #350,%d0','cmp.l   #411,%d0').replace("entries=['transport77'","entries=['event145','classify145','dest105_list','dest105_lookup','dest105_eval','collect105','append105','id105','eligible98','turn98','shift_page','shift_visible','select97','shift_record','transport77'")
 exec(compile(src,'mod22+97','exec'),m.__dict__)
