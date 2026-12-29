"""Build only from the local HW104 components. All native code sites are version checked."""
import struct
def setup(m,y,pg):
 prev=pg.extend
 def extend(t,edit):
  prev(t,edit)
  def data(f):return (y/f).read_text()
  c=t/'mod22.c'
  edit(c,'static Voice voice[16];','static Voice voice[16];\n'+data('extra.inc'))
  edit(c,'u16 *cell[16],backup[16];int n=0;', 'u16 *cell[16],backup[16];int n=0;live105=0;')
  edit(c,'cell[n]=p;', 'if(cycle105(p-k,k))continue;\n        cell[n]=p;')
  edit(c,'if(!ext_live){tx100[i].kind=0;continue;}','if(!ext_live && !(live105&(1u<<i))){tx100[i].kind=0;continue;}')
  edit(c,'        int fresh=a!=x->sound;', '''        u16 tmp[20];
        int active=a && (live105&(1u<<i));
        if(active){
            copy105(tmp,v?v:ext_default);v=tmp;
            Routed105 *r=routed105+i;
            for(int j=2;j>=0;j--)if(r->slot[j])target105(v,r->slot[j],r->amount[j]);
        }
        int fresh=a!=x->sound;''')
  edit(c,'        if(!x->y||v[7]==16384||slot<25', '''        if(slot>=109 && slot<=127 && x->y){
            if(!active){copy105(tmp,v);v=tmp;}
            target105(v,slot,(x->y*(v[7]-16384))>>14);
            goto pulse;
        }
        if(!x->y||v[7]==16384||slot<25''')
  edit(c,'    perform77();','    live105=0;\n    perform77();')
  with (t/'envhooks.S').open('a') as p:p.write('\n'+data('extra.S'))
  edit(t/'setter.c','    if(was==which)return;', '''    if(was==which)return;
    /* A confirmed insert change must not reinterpret an old target. */
    for(unsigned j=0;j<3;j++){
        u8 *dest=(u8 *)sound+28+16*j;
        if(*dest>=109 && *dest<=127){dest[0]=0;dest[1]=0;}
    }
    if((ext_get(sound,3)>>8)>=109)ext_set(sound,3,0);''')
  # Leave the displaced stock signatures intact for version checks.
  # Convert DEST on the two existing pre-conversion callbacks instead.
  edit(t/'hooks.S','    .globl  lfo4_load_displaced', '''    moveq #6,%d2
    jmp 0x400dd2ae
    .globl  lfo4_load_displaced''')
  edit(t/'hooks.S','    .globl  lfo4_save_displaced', '''    jmp 0x400dd74e
    .globl  lfo4_save_displaced''')
  # The load stub's machine limit is patched by the original builder.
  p=t/'hooks.S'
  s=p.read_text()
  import re
  limit=int(re.search(r'lfo4_load_displaced:.*?moveq\s+#(\d+),%d2',s,re.S)[1])
  assert limit>=15
  edit(p,'    moveq #6,%d2\n    jmp 0x400dd2ae',f'    moveq #{limit},%d2\n    jmp 0x400dd2ae')
  edit(t/'store.c','    lfo4_loads++;','''    /* Old readers see NONE. The tag occupies the normally zero
       fraction of a NONE destination, independently of the FX payload. */
    for(unsigned j=0;j<3;j++){
        unsigned id=s[54+2*j],tag=s[55+2*j];
        unsigned dest=id<=106?((const u32 *)0x401fd0b0u)[id]:0;
        if(!id && tag>=0xc0 && tag<=0xda)dest=101+tag-0xc0;
        ((u8 *)live)[28+16*j]=dest;
        ((u8 *)live)[29+16*j]=0;
    }
    lfo4_loads++;''')
  edit(t/'store.c','    lfo4_saves++;','''    for(unsigned j=0;j<3;j++){
        unsigned code=((const u8 *)live)[28+16*j];
        s[54+2*j]=code<100?((const u32 *)0x401fcf20u)[code]:0;
        s[55+2*j]=(code>=101&&code<=127)?0xc0+code-101:0;
    }
    lfo4_saves++;''')
  for name in ['mod22.c','hooks.S','store.c']:(y/'cf'/name).write_text((t/name).read_text())
 pg.extend=extend
 prevpatch=pg.patch
 def patch(main,code,base):
  prevpatch(main,code,base)
  def hook(va,orig,stub,jsr=False):
   at=va-base
   orig=bytes.fromhex(orig);assert main[at:at+len(orig)]==orig,hex(va)
   main[at:at+len(orig)]=(b'\x4e\xb9' if jsr else b'\x4e\xf9')+struct.pack('>I',code[stub])+b'\x4e\x71'*((len(orig)-6)//2)
  hook(0x40036758,'4eb9400dc02a','dest105_lookup',True)
  hook(0x400395be,'4a39405c6dd0','dest105_list')
  hook(0x40137a96,'b2876538206f0034','dest105_eval')
  assert main[0x40137a9e-base:0x40137ab8-base].hex()=='736c00524df07a000681ffffc000d281a0010800a1c02540006c'
  # 128 capacity; stock scanner still visits only 0..100.
  assert main[0x4003956c-base:0x40039570-base].hex()=='48780065'
  main[0x4003956f-base]=128
 pg.patch=patch
