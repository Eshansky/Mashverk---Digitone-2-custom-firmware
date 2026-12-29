from pathlib import Path
def edit(name,a,b):
 q=Path(name);s=q.read_text();assert s.count(a)==1,(name,a);q.write_text(s.replace(a,b))
edit('group138.h','n==4 || n>=19','n==4 || n==19 || n>21')
edit('tdm.inc','#include "fastload131.inc"','#include "fastload131.inc"\n#include "link144.inc"')
edit('tdm.inc','magic==0xa56b72u','magic==0xa56b72u || magic==0xa54b44u')
edit('tdm.inc','    if(mutating||','    if(send144(t,!mutating&&(wt_send||dirty109[0]||dirty109[1])))return;\n    if(mutating||')
edit('buses136.inc','static void bus_prepare136(void){','/*144*/\nstatic void bus_prepare136(void){')
edit('buses136.inc','if(!mask&&!old)return;', 'if(!mask&&!old&&!owned144)return;')
edit('buses136.inc','    u32 forbid=', '''    u32 mute144=*(volatile u32 *)0x80005218u,solo144=*(volatile u32 *)0x8000521cu;
    mask&=~controls144(kit,mask&~gate,solo144?~solo144:mute144);
    if(!mask&&!old){right136=0;return;}
    u32 forbid=''')
edit('mod136.py',"data('buses136.inc').replace", "data('buses136.inc').replace('/*144*/',data('bus144.inc')).replace")
q=Path('pulse102.inc')
s=q.read_text();fun=s[s.index('static inline void pulse_tick'):];assert fun.strip().endswith('}')
a=fun.index('    unsigned ph')
fun='static inline void pulse144(Pulse *p,const u16 *v,int fresh,u16 *vol){\n'+fun[a:]
fun=fun.replace('if(trig && v[14])ph=k=0;','').replace('        u16 *vol=(u16 *)(FRAME+146*i+168+2*90);','')
q.write_text(s+'\n'+fun)
