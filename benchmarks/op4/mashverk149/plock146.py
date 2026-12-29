"""Extend the existing slide lanes, never index a slot outside 0..100."""
from pathlib import Path
import json
root146=Path(__file__).parent
def slides146(root):
 p=root/'slides/slide.c'
 s=p.read_text()
 def rep(a,b,n=1):
  nonlocal s
  assert s.count(a)==n,(a,s.count(a))
  s=s.replace(a,b)
 rep('    return k == 0 ? SL_RAM_SLD : SL_RAM_SLEN;', '    return k < 2 ? SL_RAM_SLD+k : 83+k-2;')
 rep('    return h == SL_RAM_SLD || h == SL_RAM_SLEN;', '    return h == SL_RAM_SLD || h == SL_RAM_SLEN || (h>=83 && h<=90);')
 rep('    return h == SL_RAM_SLD ? 0 : 1;', '    return h<83 ? h-SL_RAM_SLD : 2+h-83;')
 rep('step > 127 || k > 1','step > 127 || k > 9',2)
 rep("static int held(struct held *h)\n{\n    u8 *obj = HELD_OBJ;", "static int held_grid146(struct held *h, u8 *obj)\n{")
 rep("if (held(&h)) {","if (held_grid146(&h,HELD_OBJ)) {")
 rep("if (!held(&h))","if (!held_grid146(&h,HELD_OBJ))",2)
 rep('};\n_Static_assert(SL_EXT', '''    u32 fxmask;
    u16 fx[8];
};
_Static_assert(SL_EXT''')
 rep('    e->sld = e->slen = 0xFFFF;', '''    e->sld = e->slen = 0xFFFF;
    e->fxmask = 0;''')
 rep('        if (seen == 3)\n            break;','''        if(k>=2 && value<=0x87f && (value&0x80)==0){
            e->fx[k-2]=value;
            e->fxmask |= 1u<<(k-2);
        }
        if(seen==1023)break;''')

 rep('s[0] = m[0] == SL_RAM_SLD ? SL_ID_SLD : SL_ID_SLEN;', 's[0] = m[0]>=83 ? 208+(m[0]-83) : (m[0] == SL_RAM_SLD ? SL_ID_SLD : SL_ID_SLEN);')
 rep('s[0] != SL_ID_SLEN)', 's[0] != SL_ID_SLEN && (s[0]<208 || s[0]>215))')
 rep('m[0] = s[0] == SL_ID_SLD ? SL_RAM_SLD : SL_RAM_SLEN;', 'm[0] = s[0]>=208 ? 83+s[0]-208 : (s[0] == SL_ID_SLD ? SL_RAM_SLD : SL_RAM_SLEN);')
 rep('void sl_pre(u32 v, u32 t)', '''/* Keep the previous voice isolated even on a note without any lock list. */
struct fxstate146 {u32 mask,track; u16 value[8];};
struct fxstate146 fxstate146[16] D = {0};
_Static_assert(__builtin_offsetof(struct ext,fxmask)==12,"lock list layout");
void sl_pre(u32 v, u32 t)''')
 rep('    sl_v[v].n = 0;\n    sl_on &= ~(1u << v);\n    u32 f', '    fxstate146[v].mask=0;\n    sl_v[v].n = 0;\n    sl_on &= ~(1u << v);\n    u32 f')
 rep("    trigger(v, t, list);",'''    const struct ext *e146=(const struct ext *)(list+SL_EXT);
    if((e146->magic>>8)==(0x534c00u|t) && e146->fxmask && e146->fxmask<=255){
        struct fxstate146 *fx=fxstate146+v;
        if(fx->track!=t)fx->mask=0;
        fx->track=t;
        for(u32 i=0;i<8;i++)if((e146->fxmask>>i)&1)fx->value[i]=e146->fx[i];
        fx->mask|=e146->fxmask;
    }
    trigger(v, t, list);''')
 rep('void sl_tcopy(u32 off, void *ctx, u32 step)', '''static u16 fxclip146[TCLIP][8] D={[0 ... TCLIP-1]={[0 ... 7]=0xffff}};
void sl_tcopy(u32 off, void *ctx, u32 step)''')
 rep('    sl_tclip[e] = 0xFFFFFFFFu;', '''    sl_tclip[e] = 0xFFFFFFFFu;
    for(u32 i=0;i<8;i++)fxclip146[e][i]=0xffff;''')
 rep('    sl_tclip[e] = sl_lock_get', '''    for(u32 i=0;i<8;i++)fxclip146[e][i]=sl_lock_get(table,t,step,2+i);
    sl_tclip[e] = sl_lock_get''')
 rep('    if (c == 0xFFFFFFFFu)\n        return;', '')
 rep('    for (u32 k = 0; k < 2; k++) {\n        u32 v = (c >> (16 * k)) & 0xFFFF;', '''    for (u32 k = 0; k < 10; k++) {
        u32 v = k<2 ? (c >> (16 * k)) & 0xFFFF : fxclip146[e][k-2];''')
 s+='\n'+(root146/'grid146.inc').read_text()
 p.write_text(s)
 (root146/'slide146.c').write_text(s)

def panel146(pg):
 orig=pg.extend
 def extend(t,edit):
  orig(t,edit)
  sy=json.loads((root146/'cf/hw41/symbols.json').read_text())
  assert all(0x46ac0000<=sy[k]<0x46af0000 for k in ['fxgrid146','fxstate146'])
  defs=('#define FXGRID146 ((int(*)(void*,u32,u16*,int,int,int,int))0x%xu)\n#define FXSTATE146 ((Fx146 *)0x%xu)\n'%(sy['fxgrid146'],sy['fxstate146']))
  f=t/'mod22.c'
  edit(f,'typedef struct {int y,phase,step;u32 wait;} Contour145;',defs+(root146/'row146.inc').read_text()+'\ntypedef struct {int y,phase,step;u32 wait;} Contour145;')
  edit(f,'    u16 locked[128],param[101],extra[20];','    u16 locked[128],param[101],extra[20];\n    Fx146 fx;')
  edit(f,'    g->mask[0]=g->mask[1]', '    g->fx.mask=0;\n    g->mask[0]=g->mask[1]')
  edit(f,'    if(n>101)return;\n    p+=20;', '''    if(n>101)return;
    const u32 *ext=(const u32*)(p+1600);
    if((ext[0]>>8)==(0x534c00u+(unsigned)(g-gr145)) && ext[3] && ext[3]<=255){
        for(unsigned j=0;j<8;j++)if(ext[3]&(1u<<j))g->fx.value[j]=((const u16*)(p+1616))[j];
        g->fx.mask|=ext[3];
    }
    p+=20;''')
  edit(f,'    unsigned ao=countdown145', '    if(g->fx.mask)apply146(v,&g->fx);\n    unsigned ao=countdown145')
  edit(f,'        int active=a && (live105&(1u<<i));', '''        Fx146 *f146=FXSTATE146+i;
        if(f146->mask && v && f146->track==((volatile u32*)0x80005308u)[i]){
            copy105(tmp,v);v=tmp;apply146(v,f146);
        }
        int active=a && (live105&(1u<<i));''')
  edit(f,'            copy105(tmp,v?v:ext_default);v=tmp;', '            if(v!=tmp){copy105(tmp,v?v:ext_default);v=tmp;}')
  edit(f,'if(!active){copy105(tmp,v);v=tmp;}','if(v!=tmp){copy105(tmp,v);v=tmp;}')
  f=t/'fx70.inc' 
  edit(f,'int eligible98(void *view,u32 id){',(root146/'ui146.inc').read_text()+'\nint eligible98(void *view,u32 id){')
  edit(f,'if(event[3]>=1&&event[3]<=8&&held98(view))return 1;', 'if(event[3]>=1&&event[3]<=8&&held98(view)){edit146(view,event[3]-1,event);return 1;}')
  edit(f,'        if(key<16)consumed97|=1u<<key;', '        if(key>=41 && key<=48 && !(flags&8))edit146(view,key-41,0);\n        if(key<16)consumed97|=1u<<key;')
  f=t/'panels69.inc'
  edit(f,'    if(!v || m<2 || m>8 || m==5)return;', '''    if(!v || m<2 || m>8 || m==5)return;
    u16 tmp146[20];
    unsigned mask146=0;
    if(held98(view)){
        copy105(tmp146,v);v=tmp146;mask146=preview146(view,m,tmp146);
    }''')
  edit(f,'        TEXT69(c,x+9,y,name);','''        TEXT69(c,x+9,y,name);
        if(mask146&(1u<<pos))line69(c,x-2,y,23,7,1);''')
  edit(f,'    u16 cfg=ext_get(a,13);','''    u16 cfg=ext_get(a,13);
    u16 tmp146[20];tmp146[13]=cfg;
    unsigned mask146=preview146(view,1,tmp146);
    cfg=tmp146[13];''')
  edit(f,'    /* Signed encoder travel.', '''    for(unsigned i=0;i<4;i++)if((mask146>>i)&1)line69(c,22+26*i,27,23,7,1);
    /* Signed encoder travel.''')
  edit(f,'    int editing=editor73(view,sound);','''    int editing=editor73(view,sound);
    if(!editing&&held98(view)){
        u16 val[8];unsigned mask=view146(view,0,val);
        static const u8 display[]={0,1,2,3,7,0,0,4};
        for(unsigned j=0;j<8;j++)if(mask&(0x9fu&(1u<<j))){
            v[display[j]]=val[j];locks[display[j]]=1;
        }
    }''')
  for n in ['mod22.c','fx70.inc','panels69.inc']:(root146/'cf'/n).write_bytes((t/n).read_bytes())
 pg.extend=extend
