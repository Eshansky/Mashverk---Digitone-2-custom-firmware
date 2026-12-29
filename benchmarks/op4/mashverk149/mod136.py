import struct
def install(mod,pg,root):
 old=pg.extend
 def extend(t,edit):
  old(t,edit)
  def data(n):return (root/n).read_text()
  c=t/'mod22.c'
  edit(t/'page.c','325,327,0,324','325,327,328,324')
  edit(t/'page.c','static void build(void);',data('labels137.inc')+'\nstatic void build(void);')
  edit(t/'page.c','    return (u32)lfo4_page_record;',"""    u32 kit=*(volatile u32 *)0x800052a0u;
    u32 tr=*(volatile u8 *)0x42431a6cu;
    if(tr<16 && kit>=0x40000400u && kit<=0x46800000u-52u-16u*1163u)
        labels137(ext_get(kit+52u+tr*1163u,6)&31);
    return (u32)lfo4_page_record;""")
  edit(t/'widget.c','    if(entry>=350','    if(entry==328)return DN2_COMPANION+DN2_COMPANION_STRIDE*40;\n    if(entry>=350')
  edit(t/'getter.c','    if(slot>=120){','    if(slot==107){value=(ext_get(sound,6)&31)<<8;}else if(slot>=120){')
  edit(t/'setter.c','    if(slot>=109){','''    if(slot==107){
        unsigned n=value>>8;
        ext_set(sound,6,0x2300|(n<=16?n:16));announce(sound,holder);return;
    }
    if(slot>=109){''')
  # Keep existing packed effects and 15-bit depth intact. Use the explicitly
  # reserved fractional bytes of the three discrete LFO destinations. Each
  # carries a 5-bit extended destination and source bits, all three are tagged.
  st=t/'store.c'
  edit(st,'    u16 value[EXT_PARAMS];\n    u32 k, any = 0;', '''    u16 value[EXT_PARAMS];
    u32 k, any = 0;
    u8 *bus139=(u8 *)live;
    if(s[244]==19 && (bus139[94]!=0x39||bus139[95]!=0x47)){
        bus139[96]=64;bus139[97]=0;bus139[94]=0x39;bus139[95]=0x47;
    }''')
  edit(st,'    /* Old readers see NONE.', '''    unsigned src136=0;
    if(s[55]>=32 && s[55]<160 && s[57]>=32 && s[57]<160 &&
       s[59]>=160 && s[59]<192 && (s[55]&31)<=27 && (s[57]&31)<=27 && (s[59]&31)<=27)
        src136=1+((s[55]>>5)-1)+4*((s[57]>>5)-1);
    /* Old readers see NONE.''')
  edit(st,'        unsigned dest=id<=106?', '''        if(src136)tag=(tag&31)?0xbf+(tag&31):0;
        unsigned dest=id<=106?''')
  edit(st,'    lfo4_loads_carrying++;','    value[6]=(u16)(0x2300|src136);\n    lfo4_loads_carrying++;')
  edit(st,'    lfo4_saves++;','''    if(v && (v[6]&31) && (v[6]&31)<=16){
        unsigned n=(v[6]&31)-1;
        for(unsigned j=0;j<3;j++){
            unsigned tag=s[55+2*j];
            s[55+2*j]=((j==2?5:1+((n>>(2*j))&3))<<5)|(tag?tag-0xbf:0);
        }
    }
    lfo4_saves++;''')
  edit(st,'    if(m==5)return v;', '''    if(m==5){
        if((v[6]&31)==0)return v;
        for(unsigned j=0;j<8;j++)out[j]=v[j];
        out[6]=0x2300;
        return out;
    }''')
  edit(st,'if(!(v[13]&0x8000))return pulse_pack(out,v,s);','''if(!(v[13]&0x8000)){
        const u16 *w=pulse_pack(out,v,s);
        if(w==v && (v[6]&31)){
            for(unsigned j=0;j<8;j++)out[j]=v[j];
            out[6]=0x2300;
            return out;
        }
        return w;
    }''')
  coeff='static const unsigned short coeff136[128]={'+','.join(str(round(32768/(1+0.09*j*j))) for j in range(128))+'};\n'
  edit(c,'static u32 route77,group77;', 'static u32 route77,group77,postSources148;')
  # Only the live send boost changes ownership. Voice FILT, TAIL and the
  # original kit/lock sends continue through their existing paths.
  edit(c,'        if(a[0]!=dub)a[0]=move77(a[0],dub,1280);\n        if(a[1]!=wash)a[1]=move77(a[1],wash,1280);','''        int post=postSources148&(1u<<tr);
        int d=post?0:dub,w=post?0:wash;
        if(a[0]!=d)a[0]=move77(a[0],d,1280);
        if(a[1]!=w)a[1]=move77(a[1],w,1280);''')
  edit(c,'void env_tick(void){',data('exchange136.h')+data('group138.h')+data('buses145.inc')+coeff+data('follow136.inc')+data('control145.inc')+data('bus145.inc')+'''void env_tick(void){
    refresh136();bus_prepare136();''')
  edit(c,'        Voice *x=voice+i;u32 a=SOUND(i);','''        if(right136&(1u<<i))continue;
        Voice *x=voice+i;u32 a=held136[i]?held136[i]:SOUND(i);''')
  edit(c,'        if(on&(1<<i)){','''        unsigned source=v[6]&31;
        if(source&&source<=16){
            if(fresh)x->step=0;
            follower136(i,x,v,source,on&(1<<i));
            x->stage=0;
        }else{
        if(input136[i]){input136[i]=0;x->stage=x->y=0;}
        if(on&(1<<i)){''')
  edit(c,'        int slot=v[3]>>8;', '        }\n        int slot=v[3]>>8;')
  edit(c,'    perform77();','    perform77();bus_finish136();')
  edit(c,'k+233+(m==7?', 'k+233+(m==8?49:m==7?')
  edit(c,'(id<341||id>348)', '(id<341||id>348)&&(id<393||id>401)')
  edit(c,'325,327,0,324','325,327,328,324')
  edit(c,'void env_draw(void *view,void *c){','extern void labels137(unsigned);\n'+data('meterui137.h')+data('moddraw136.inc')+'\nvoid env_draw(void *view,void *c){')
  edit(c,'    int adsr[4];','''    int adsr[4];u8 hint=0;
    int source=(((Get)0x4006538e)(view,328,&hint)>>8)&31;
    if(source>16)source=0;
    labels137(source);''')
  edit(c,'        if(!id){','''        if(i==5){src_draw136(c,source,hint);continue;}
        if(!id){''')
  edit(c,'    ((Graph)0x400654ac)', '''    if(source)follow_draw136(c,adsr,source);
    else ((Graph)0x400654ac)''')
  with (t/'envhooks.S').open('a') as file:file.write('\n'+data('event145.S'))
  import spread140c;spread140c.install(t,edit)
  for name in ['mod22.c','page.c','store.c','setter.c','getter.c','widget.c']:(root/'cf'/name).write_bytes((t/name).read_bytes())
 pg.extend=extend
 oldpatch=pg.patch
 def patch(main,code,base):
  oldpatch(main,code,base)
  at=0x40026566-base
  assert main[at:at+6]==bytes.fromhex('202800206d10')
  main[at:at+6]=bytes.fromhex('4ef9')+struct.pack('>I',code['event145'])
 pg.patch=patch
 oldrec=mod.records97
 def rec(r,label):
  oldrec(r,label)
  def string(s):
   where=0x46900000+len(r)
   r.extend(s.encode()+b'\0')
   return where
  for k,v in [(12,107),(16,0),(20,16<<8),(24,0),(28,0),(48,string('Envelope Source')),(56,string('SRC'))]:
   struct.pack_into('>I',r,(328-1)*60+k,v)
  r[(328-1)*60+60:(328-1)*60+68]=r[(321-1)*60+60:(321-1)*60+68]
  if len(r)%2:r.append(0)
 mod.records97=rec
