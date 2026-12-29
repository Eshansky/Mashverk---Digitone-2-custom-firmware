#include "ext.h"
#include "times.h"
#define FRAME 0x80005e60u
#define SOUND(i) (*(u32 *)(0x800052a8u+4*(i)))
#define SLOT_ID ((u32(*)(u32,u32,u32))0x400dc02a)
#include "pulse69.inc"
typedef struct {u32 sound;int stage,y,step;} Voice;
static Voice voice[16];
static int time_of(u16 x){return ticks[(x>>8)&127];}
static u16 apply(u32 sound,int slot,u16 old,int delta){
    u8 *s=(u8 *)sound;
    u32 id=SLOT_ID(slot,s[222],s[223]);
    if(!id||(id>320&&id!=331&&(id<341||id>348)))return old;
    int *rec=(int *)(0x468fffccu+60*id);
    int val=(int)old+delta;
    if(val<rec[2])val=rec[2];
    if(val>rec[3])val=rec[3];
    if(s[222]==6 && (slot==30||slot==31||slot==36||slot==38||(slot>=40&&slot<=43)))
        val=(val&0xff00)|(old&127);
    return val;
}
/* LFOs are evaluated before this block's voice frame is assembled. Temporarily
   change their inputs using the last envelope sample, then restore the mirror. */
u32 env_pre(u32 m,u32 b,u32 c,u32 d,u32 e,u32 f,u32 g){
    u16 *cell[16],backup[16];int n=0;
    if(ext_live)for(int i=0;i<16;i++){
        u32 a=SOUND(i);
        if(!a||voice[i].sound!=a||!voice[i].y)continue;
        u16 *v=ext_find(a);
        if(!v||v[7]==16384)continue;
        int k=v[3]>>8;
        if(k<1||k>24)continue;
        u16 *p=(u16 *)(m+34+202*i+2*k);
        cell[n]=p;backup[n++]=*p;
        *p=apply(a,k,*p,(voice[i].y*(v[7]-16384))>>14);
    }
    u32 ret=((u32 (*)(u32,u32,u32,u32,u32,u32,u32))OLD)(m,b,c,d,e,f,g);
    while(n){n--;*cell[n]=backup[n];}
    return ret;
}
/* OP-4 packs page 6 in the low bytes of eight SYN words. The stock
   parameter mirror uses those bytes for Q8.8 fractions during a live
   edit. Use the actual voice sound for the selectors, and leave the
   high bytes from the mirror (including p-locks and LFOs) intact.
   Called after the stock copy. apply() below preserves these bytes. */
static inline void op4_page6(int i,const u8 *s){
    u8 *p=(u8 *)(FRAME+146*i+169);
    #define RESTORE(slot) p[2*(slot)]=s[21+2*(slot)]&127
    RESTORE(30);RESTORE(31);RESTORE(36);RESTORE(38);
    RESTORE(40);RESTORE(41);RESTORE(42);RESTORE(43);
    #undef RESTORE
}
void env_tick(void){
    int on=*(u16 *)(FRAME+34),off=*(u16 *)(FRAME+36);
    for(int i=0;i<16;i++){
        Voice *x=voice+i;u32 a=SOUND(i);
        if(a && ((const u8 *)a)[222]==6)op4_page6(i,(const u8 *)a);
        if(!ext_live)continue;
        u16 *v=a?ext_find(a):0;
        int fresh=a!=x->sound;
        if(!v||fresh){x->sound=a;x->stage=x->y=0;}
        if(!v){pulses[i].gain=0;continue;}
        if(!v[3] || v[7]==16384){
            x->y=x->stage=0;
            goto pulse;
        }
        if(on&(1<<i)){
            if(v[5])x->y=0;
            x->stage=1;x->step=1+(32767-x->y)/time_of(v[0]);
        }else if((off&(1<<i))&&x->stage&&x->stage!=4){
            x->stage=4;x->step=1+x->y/time_of(v[4]);
        }
        if(x->stage==1){
            x->y+=x->step;if(x->y>=32767){x->y=32767;x->stage=2;}
        }else if(x->stage==2 || x->stage==3){
            int sus=(v[2]&0x7fff)*32767/32512;
            if(sus>32767)sus=32767;
            if(x->stage==3)x->y=sus;
            else{
                int span=x->y-sus;
                if(span>0)x->y-=1+span*5/time_of(v[1]);
                if(x->y<=sus){x->y=sus;x->stage=3;}
            }
        }else if(x->stage==4){x->y-=x->step;if(x->y<=0)x->y=x->stage=0;}
        int slot=v[3]>>8;
        if(!x->y||v[7]==16384||slot<25||slot>99||slot==93||slot==94)goto pulse;
        u16 *p=(u16 *)(FRAME+146*i+168+2*slot-(slot>=95?4:0));
        *p=apply(a,slot,*p,(x->y*(v[7]-16384))>>14);
pulse:
        /* Gate the final AMP volume, including a possible MOD destination. */
        if(v[15])pulse_tick(i,v,on&(1<<i),fresh);
        else pulses[i].gain=0;
    }
}
/* Same cell call and ADSR renderer as the FLTR view (0x4006eb18, 0x4006ec40).
   Widget records for A-D and E are bound to FLTR's 45..48 and 50.
   G/H use the MOD destination and depth rows. Keep original Q8.8 words. */
typedef void (*Cell)(void *,void *,int,int,int,int,int,int,int,int,int);
typedef void (*Graph)(void *,void *,int,int,int,int,int,int,int);
typedef int (*Select)(void *,int);
typedef int (*Get)(void *,int,u8 *);
void env_draw(void *view,void *c){
    static const int ids[]={321,322,323,325,327,0,324,329};
    u32 *vt=*(u32 **)view;
    void *focus=(u8 *)view+148;
    int adsr[4];
    for(int col=0;col<4;col++)for(int row=0;row<2;row++){
        int i=col+4*row,id=ids[i],x=24+26*col,y=row?0:27;
        if(!id){
            ((void(*)(void *,u32,int,int,int))0x401157fc)(c,0x446452a8,x+1,y+7,0);
            continue;
        }
        u8 locked=0;
        int word=((Get)0x4006538e)(view,id,&locked);
        if(!row)adsr[col]=word;
        int active=locked||(((Select)0x40113558)(focus,i)&255);
        int selected=((Select)0x40113346)(focus,i);
        ((Cell)vt[180/4])(view,c,x,y,id,word,selected,locked,active,!row,0);
    }
    ((Graph)0x400654ac)(view,c,0,0,0,adsr[0],adsr[1],adsr[2],adsr[3]);
    ((void(*)(void *,void *,int))vt[184/4])(view,c,0);
    ((void(*)(void *,void *,int,int,int))0x4006598a)(view,c,4,3,7);
}

#include "panels69.inc"
