from pathlib import Path
def edit(f,a,b):
 p=Path(f);s=p.read_text();assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b))
edit('insert_ui.py',"entries=['dest105_list'","entries=['event145','classify145','dest105_list'")
edit('mod136.py',"data('buses136.inc').replace('/*144*/',data('bus144.inc')).replace('#include \"exchange136.h\"','')+coeff+data('follow136.inc')","data('buses136.inc').split('/*144*/')[0].replace('#include \"exchange136.h\"','')+coeff+data('follow136.inc')+data('control145.inc')+data('bus145.inc')")
edit('mod136.py',"  import spread140c;", """  with (t/'envhooks.S').open('a') as file:file.write('\\n'+data('event145.S'))
  import spread140c;""")
edit('mod136.py',' pg.extend=extend',""" pg.extend=extend
 oldpatch=pg.patch
 def patch(main,code,base):
  oldpatch(main,code,base)
  at=0x40026566-base
  assert main[at:at+6]==bytes.fromhex('202800206d10')
  main[at:at+6]=bytes.fromhex('4ef9')+struct.pack('>I',code['event145'])
 pg.patch=patch""")
a=Path('bus144.inc').read_text()
a=a.replace('    u32 taking=0,count=0;', '''    u32 taking=0,count=0,pat=X136->seq;
    u32 tempo=((volatile u16 *)FRAME)[108];
    if(tempo<1200||tempo>48000)tempo=14400;''')
a=a.replace('        unsigned gain=s[94]', '        unsigned gain=s[94]')
a=a[:a.index('        unsigned gain=')]+'''        Group145 *g=gr145+t;
        if(g->kit!=kit||g->pattern!=pat||epoch145-g->last>1)init145(g,kit,pat,t);
        g->last=epoch145;
        resolve145(g,s,t,X136->gated&(1u<<t),tempo);
        u16 *d=g->param,*v=g->extra;
        unsigned gain=d[38]>>8,level=signed136(kit+20,t)>>8,pan=d[89]>>8;
        if(pan>127)pan=127;
        unsigned m=machine100(v[13]);
        unsigned vol=(mute&(1u<<t))?0:(((level>127?127:level)*(unsigned)d[90]+128)>>8);
'''+a[a.index('        if(!m&&v[15]'):]
a=a.replace('pulse144(&gate144[t],v,kit144!=kit','pulse144(&gate144[t],v,((g->hit&1)&&v[14])||kit144!=kit')
a=a.replace('r[3]=param144(s,43);','r[3]=d[43]>>8;')
a=a.replace('r[7]=param144(s,67);r[8]=param144(s,68);','r[7]=(d[67]>>8)&127;r[8]=(d[68]>>8)&127;')
a=a.replace('r[9]=param144(s,65);','r[9]=(d[76]&0x7f00)|((d[77]>>8)&127)|((d[78]&256)?128:0);')
a=a.replace('r[19]=param144(s,86);r[20]=param144(s,87);r[21]=param144(s,88);','''r[19]=((d[86]>>8)&127)|(d[95]&0x7f00)|((d[97]&256)?128:0);
        r[20]=((d[87]>>8)&127)|(d[96]&0x7f00);
        r[21]=((d[88]>>8)&127)|(d[98]&0x7f00)|((d[99]&256)?128:0);''')
a=a.replace('r[22]=param144(s,66);r[23]=param144(s,77);','''r[22]=(d[66]>>8)&127;
        r[23]=((d[65]>>8)&127)|(d[70]&0x7f00);
        if(r[6]==7){
            r[2]|=d[69]&0x7f00;r[3]|=d[71]&0x7f00;
            r[8]|=d[72]&0x7f00;r[22]|=d[73]&0x7f00;r[23]=(r[23]&127)|(d[74]&0x7f00);
        }
        g->hit=0;''')
a+="""
static void bus_prepare136(void){
    unsigned mask=X136->valid;
    ++epoch145;
    if(!mask&&!owned144)return;
    u32 kit=*(volatile u32 *)0x800052a0u,pat=*(volatile u32 *)0x42c5a9a0u;
    if(!valid145(kit,52+16*1163)||kit!=X136->kit||pat!=X136->seq||!seq136||age136>=32)mask=0;
    u32 mute=*(volatile u32 *)0x80005218u,solo=*(volatile u32 *)0x8000521cu;
    controls144(kit,mask,solo?~solo:mute);
}
static inline void bus_finish136(void){}
"""
Path('bus145.inc').write_text(a)
edit('mod136.py',"data('buses136.inc').split('/*144*/')[0].replace('#include \"exchange136.h\"','')","data('buses145.inc')")
x=Path('buses136.inc').read_text().split('/*144*/')[0]
Path('buses145.inc').write_text('static u32 seq136,age136;\n'+x[x.index('static unsigned short'):x.index('static unsigned idle')]+x[x.index('static u32 held136'):])
