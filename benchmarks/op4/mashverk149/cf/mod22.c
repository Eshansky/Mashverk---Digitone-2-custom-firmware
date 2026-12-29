#include "ext.h"
#include "times.h"
#define FRAME 0x80005e60u
#define SOUND(i) (*(u32 *)(0x800052a8u+4*(i)))
#define SLOT_ID ((u32(*)(u32,u32,u32))0x400dc02a)
#include "pulse69.inc"
typedef struct {u32 sound;int stage,y,step;} Voice;
static Voice voice[16];
/* Selectors, reset switches and destinations cannot themselves be targeted. */
static inline int env105(unsigned k){
    return k==101||k==102||k==103||k==105||k==108;
}
static inline int allowed105(unsigned m,unsigned k){
    if(m==5)return 0;
    if(m==0)return k==109||k==110||(k>=111&&k<=113)||k==116;
    if(m==1)return k==117||k==119;
    if(m==7&&k==124)return 0;
    return k>=120&&k<=127&&(m!=3||(k!=124&&k!=125));
}
static inline unsigned record105(unsigned m,unsigned k){
    if(env105(k))return k==108?329:220+k;
    if(!allowed105(m,k))return 0;
    return k<117?k+224:k+233+(m==8?49:m==7?32:m==6?24:m==4?16:m==3?8:0);
}
unsigned id105(u32 a,unsigned k){
    return a && k>=101 && k<=127 ? record105(machine100(ext_get(a,13)),k):0;
}
void append105(u32 *set,u32 **vec,u32 mask){
    if(!set||!vec||!vec[0]||mask==0 || (mask!=0x1e00 && mask!=0xe00 && mask!=0x600 && mask!=0x200))return;
    if(!*set||((u32 *)*set)[20]!=0x40036720u)return;
    u32 *holder=(u32 *)set[4];
    if(!holder||!*holder)return;
    u32 a=((u32(*)(u32 *))((u32 *)*holder)[10])(holder);
    if(!a || ((u8 *)a)[222]==4)return;
    u32 m=machine100(ext_get(a,13));
    for(unsigned k=mask==0x200?109:101;k<=127;k++){
        u32 id=record105(m,k);
        if(id && vec[1]<vec[2])*vec[1]++=id;
    }
}

/* Slot numbers above 100 have per-voice signed contributions, never an
   index into the next voice. Reset the valid bitmap every evaluator call. */
typedef struct {int slot[3],amount[3];} Routed105;
static Routed105 routed105[16];
static unsigned live105;
void collect105(unsigned i,unsigned j,unsigned k,int amount){
    if(i>=16 || j>=3 || k<101 || k>127)return;
    Routed105 *r=routed105+i;
    if(!(live105&(1u<<i))){
        live105|=1u<<i;
        r->slot[0]=r->slot[1]=r->slot[2]=0;
    }
    r->slot[j]=k;r->amount[j]=amount;
}
/* ENV -> LFO -> ... -> ENV is disabled at the ENV output. */
static int cycle105(const u16 *p,unsigned dst){
    for(unsigned i=0;i<3 && dst && dst<=24;i++)dst=p[4+8*((dst-1)>>3)]>>8;
    return env105(dst);
}
static inline int bound105(int x,int lo,int hi){
    return x<lo?lo:x>hi?hi:x;
}
static void target105(u16 *v,unsigned k,int d){
    if(!d)return;
    if(env105(k)){
        int j=k-101;
        v[j]=bound105(v[j]+d,0,k==108?32767:32512);
        return;
    }
    unsigned m=machine100(v[13]);
    if(!allowed105(m,k))return;
    if(!m){
        int lo=k==110?1:0,hi=k==109?7:k==110?16:127;
        if(k==109||k==110)d=(d*(hi-lo))/127;
        int j=k-101;
        v[j]=bound105(v[j]+d,lo<<8,hi<<8);
        return;
    }
    int step=d<0?-((-d+128)>>8):(d+128)>>8;
    if(m==1){
        unsigned sh=k==119?8:0;
        int n=bound105(((v[13]>>sh)&127)+step,0,k==117?126:127);
        v[13]=(v[13]&~(127u<<sh))|((unsigned)n<<sh);
        return;
    }
    unsigned j=lane100(k-120);
    v[j]=(v[j]&0xff00)|bound105((v[j]&127)+step,0,127);
}
static void copy105(u16 *out,const u16 *in){
    for(unsigned j=0;j<20;j++)out[j]=in[j];
}

static int time_of(u16 x){return ticks[(x>>8)&127];}
static u16 apply(u32 sound,int slot,u16 old,int delta){
    u8 *s=(u8 *)sound;
    u32 id=SLOT_ID(slot,s[222],s[223]);
    if(!id||(id>320&&id!=410&&id!=331&&(id<341||id>348)&&(id<393||id>401)))return old;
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
    u16 *cell[16],backup[16];int n=0;live105=0;
    if(ext_live)for(int i=0;i<16;i++){
        u32 a=SOUND(i);
        if(!a||voice[i].sound!=a||!voice[i].y)continue;
        u16 *v=ext_find(a);
        if(!v||v[7]==16384)continue;
        int k=v[3]>>8;
        if(k<1||k>24)continue;
        u16 *p=(u16 *)(m+34+202*i+2*k);
        if(cycle105(p-k,k))continue;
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
#define LIVE_UI 0x46adb870u
/* One-way UI -> control frame, after MOD envelope and Pulse Gate. */
typedef struct {u32 page, tracks, held[2];int last,v[8];} LivePanel;
#define UI77 ((volatile LivePanel *)LIVE_UI)
#define OWNER77 ((volatile u32 *)0x80005308u)
static u32 route77,group77,postSources148;
static int follow77[16][2];
static int move77(int a,int b,int max){
    int d=b-a;
    if(d>max)return a+max;
    if(d< -max)return a-max;
    return b;
}
static u16 send77(u16 v,int amount){
    if(!amount||v>=32512)return v;
    return v+(((32512-v)*amount+16384)>>15);
}
static u16 tail77(u16 v,int amt){
    if(!amt)return v;
    if(amt<0)return (v*(32768+amt))>>15;
    if(v>=32256)return v;
    return v+(((32256-v)*amt)>>15);
}
static void perform77(void){
    u32 tracks=UI77->page?UI77->tracks:0;
    int filt=UI77->v[0],tail=UI77->v[1];
    int dub=UI77->v[2],wash=UI77->v[3];
    static u32 drain;
    route77=0;
    if(!tracks||!(filt||tail||dub||wash)){
        if(!drain)return;
        --drain;
    }else drain=32;
    int delta=tail*440;
    /* Scale once per frame. Only advance sends that are still moving. */
    dub*=258;
    wash*=258;
    u32 selected=0;
    for(int i=0;i<16;i++){
        u32 tr=OWNER77[i];
        int take=tr<16 && (tracks&(1u<<tr)) && SOUND(i);
        if(take)selected|=1u<<i;
        int *a=follow77[i];
        if(!take){a[0]=a[1]=0;continue;}
        u16 *s=(u16 *)(FRAME+168+146*i);
        int post=postSources148&(1u<<tr);
        int d=post?0:dub,w=post?0:wash;
        if(a[0]!=d)a[0]=move77(a[0],d,1280);
        if(a[1]!=w)a[1]=move77(a[1],w,1280);
        if(delta){
            s[83]=tail77(s[83],delta);s[85]=tail77(s[85],delta);
            if(delta<0 && s[82]!=32512)s[82]=tail77(s[82],delta);
        }
        if(a[0])s[86]=send77(s[86],a[0]);
        if(a[1])s[87]=send77(s[87],a[1]);
    }
    if(filt && selected)route77=(selected<<8)|(filt+64);
}
/* 0x0100 is always the OS ping-pong flag. Legacy frames, including DIFF,
   stay bit-identical when PERF is off. Alternate a complete BRK/DIFF
   update with a four-voice filter group when the filter is active. */
#include "grid89.inc"
/* One independent spread update per free control packet. Never take
       two consecutive PERF slots. Prioritize stale state over refresh. */
static unsigned char spread140[16],sent140[16];
static unsigned scan140,turn140,changed140;
static inline unsigned next140(void){
    unsigned changed=changed140;
    if(!changed||((turn140++)&1))return 0;
    unsigned j=scan140;
    for(unsigned h=0;h<16;h++){
        j=(j+1)&15;
        if(changed&(1u<<j)){
            scan140=j;
            changed140&=~(1u<<j);
            sent140[j]=spread140[j];
            return (j==4?0x80:0x4000|((j>>1)<<9)|((j&1)<<7))|spread140[j];
        }
    }
    return 0;
}
void transport77(void){
    volatile u16 *w=(volatile u16 *)0x8000686au;
    u32 flags=*w;
    if(flags&0xfeffu)return;
    const u8 *kit=*(const u8 *volatile *)0x800052a0u;
    u32 diff=kit?(kit[18800]&127):0;
    u32 brake=UI77->page?(UI77->v[4]&127):0;
    u32 bus=route77;
    if(UI77->page){
        u32 msg=grid89(UI77->v[5]&127,brake?0:UI77->v[6]&127,UI77->v[7]);
        if(msg){*w=flags|msg;return;}
    }else {mode89=0;prev89=0;phase89=step89=0;}
    if(changed140){
        unsigned cmd=next140();
        if(cmd){*w=flags|cmd;return;}
    }
    if(bus){
        u32 k=group77++&7;
        if(k&1){
            k>>=1;
            u32 mask=(bus>>(8+4*k))&15;
            *w=flags|((k==3?5:k+1)<<12)|((mask&14)<<8)|((mask&1)<<7)|(bus&127);
            return;
        }
    }
    if(brake||bus)*w=flags|0x8000|((brake&63)<<9)|((brake&64)<<1)|diff;
    else if(diff)*w=flags|0x4400|diff;
}

/* One control byte per voice per block. A transaction always starts at MIX.
   A changed owner immediately invalidates the capture on that voice. */
typedef struct {u32 owner,kind;u16 p,gen;u8 a[8];} Tx100;
static Tx100 tx100[16];
static unsigned blocks100(unsigned size,unsigned sync){
    if(!sync)return 8+(size*size*1000u)/16129;
    static const u8 units[]={3,6,8,12,16,24,32,48,64,72,96,144};
    unsigned bpm=((volatile u16 *)FRAME)[108];
    if(bpm<1200||bpm>48000)bpm=14400;
    unsigned n=(112500u*units[(size*12)>>7]+bpm/2)/bpm;
    return n<8?8:n>1023?1023:n;
}
static void txfx100(unsigned i,const u16 *v,unsigned a){
    Tx100 *x=tx100+i;
    unsigned kind=machine100(v[13]);
    if(x->owner!=a||x->kind!=kind){
        x->owner=a;x->kind=kind;x->p=0;x->gen^=256;
    }
    unsigned p=x->p;
    if(!p){
        for(unsigned j=0;j<8;j++)x->a[j]=knob100(v,j);
        if(kind==7){
            /* 14-bit delay, four samples per unit, at most 65532 samples. */
            unsigned t=x->a[0],units=12+(t*t*14400u)/16129;
            if(x->a[4]){
                static const u8 grid[]={3,6,8,12,16,24,32,48,64,72,96,144};
                unsigned bpm=((volatile u16 *)FRAME)[108];
                if(bpm<1200||bpm>48000)bpm=14400;
                units=(900000u*grid[(t*12)>>7]+bpm/2)/bpm;
            }
            if(units>16383)units=16383;
            x->a[0]=units&127;x->a[4]=units>>7;
        }
        if(kind==3){
            unsigned n=blocks100(x->a[0],x->a[4]);
            x->a[0]=n&255;x->a[4]=n>>8;
        }
    }
    *(u16 *)(FRAME+298+146*i)= (kind==8?0x5080:kind==7?0x6080:tag100(kind))|(p<<9)|x->gen|x->a[(p+7)&7];
    x->p=(p+1)&7;
}

/* Transient work in the ColdFire's outgoing frame only. A chord shares
   one attack. Voice tails keep their own offset and choice until re-hit. */
typedef struct {u32 rnd;int mode,count,which,detune,force;} TwinGroup;
typedef struct {int detune,force;} TwinHit;
static TwinGroup twgroup[16];
static TwinHit twhit[16];
static u32 twrandom(TwinGroup *g,unsigned t){
    u32 v=g->rnd;
    if(!v)v=0x63452df1u+0x9e3779b9u*t;
    v^=v<<13;v^=v>>17;v^=v<<5;g->rnd=v;
    return v;
}
static int twpitch(int a,int d){int n=a+d;return n<0?0:n>32512?32512:n;}
static void twin_hits112(u32 voices,u32 on){
    u32 seen=0;
    for(unsigned i=0;voices;i++,voices>>=1){
        if(!(voices&1))continue;
        u16 *s=(u16 *)(FRAME+168+146*i);
        TwinHit *v=twhit+i;
        if(on&(1u<<i)){
            unsigned tr=OWNER77[i];if(tr>=16)tr=i;
            TwinGroup *g=twgroup+tr;
            if(!(seen&(1u<<tr))){
                seen|=1u<<tr;
                int mode=((s[47]>>8)+32)>>6;
                int rate=1+((s[48]>>8)&127)/8;
                int var=(s[44]>>8)&127;
                int prob=(((s[45]>>8)&127)*100+63)/127;
                if(g->mode!=mode){g->count=0;g->which=0;g->mode=mode;}
                if(g->count>=rate)g->count=0;
                if(!g->count){
                    if(mode==1)g->which=g->which==1?2:1;
                    else if(mode==2)g->which=(twrandom(g,tr)%100u<(unsigned)prob)?0:1;
                    else g->which=0;
                }
                if(mode==2&&(prob==0||prob==100))g->which=prob==0;
                g->count++;
                g->force=g->which;
                /* One held pitch deviation for both samples, max +/-25 cents. */
                int r=(int)(twrandom(g,tr)>>16)-32768;
                g->detune=(r*var)/65024;
            }
            v->detune=g->detune;v->force=g->force;
        }
        if(v->force)s[42]=v->force==2?32512:0;
        if(v->detune){
            s[32]=twpitch(s[32],v->detune);
            s[40]=twpitch(s[40],v->detune);
        }
    }
}

/* Single writer per field. The two interrupt contexts publish complete word
 * arrays before advancing the frame counter. The sequencer is read in poll. */
typedef struct {
    volatile u32 stamp,busy;
    volatile unsigned short level[16];
    volatile u32 seq,kit,thru,gated,valid;
} Exchange136;
#define X136 ((Exchange136 *)0x4689f000u)
/* BUS-only hidden SYN words 33..35. Unmarked sounds retain a single SRC.
   Store both octets as fractions. Commit byte 86 last. */
static inline u32 group138_extra(const volatile u8 *s){
    unsigned a=s[89],b=s[91];
    if(s[86]!=0x47||s[87]!=0x42||s[88]!=0x21||s[90]!=((a+17*b+53)&127))return 0;
    return a|(b<<8);
}
static inline u32 group138_allow(u32 kit,u32 dest,u32 mask){
    u32 m=mask & 65535u & ~(1u<<dest);
    for(unsigned t=0;t<16;t++){
        if(!(m&(1u<<t)))continue;
        u8 n=*(const volatile u8 *)(kit+52+1163*t+222);
        if(n==4 || n==19 || n>21)m&=~(1u<<t);
    }
    return m;
}
static u32 seq136,age136;
static unsigned short peaks136[16];
static u32 signed136(u32 a,unsigned j){
    const u8 *p=(const u8 *)(a+2*j);
    return ((u32)p[0]<<8)|p[1];
}
static u32 held136[16],right136;
static unsigned input136[16];
static void refresh136(void){
    u32 stamp=X136->stamp;
    if(stamp!=seq136){
        seq136=stamp;age136=0;
        for(unsigned i=0;i<16;i++)peaks136[i]=X136->level[i];
    }else if(age136<32)++age136;
}
static const unsigned short coeff136[128]={32768,30062,24094,18104,13430,10082,7728,6057,4847,3953,3277,2756,2347,2021,1758,1542,1363,1213,1086,978,886,805,735,674,620,572,530,492,458,427,400,375,352,331,312,295,279,264,250,238,226,215,205,196,187,179,171,164,157,151,145,139,134,129,124,120,116,112,108,104,101,98,94,91,89,86,83,81,79,76,74,72,70,68,66,65,63,61,60,58,57,55,54,53,52,50,49,48,47,46,45,44,43,42,41,40,39,39,38,37,36,36,35,34,34,33,32,32,31,31,30,30,29,28,28,28,27,27,26,26,25,25,24,24,24,23,23,23};
/* Peak detector uses the last complete telemetry frame. Time is in
 * 32-sample control blocks at 48 kHz. Q15 attack and release smoothing. */
static void follower136(unsigned i,Voice *x,const u16 *v,unsigned src,int trig){
    if(input136[i]!=src){x->y=0;x->step=0;input136[i]=src;}
    if(v[5]&&trig){x->y=0;x->step=0;}
    int gain=(v[2]>>8)&127;
    int y=age136>=32?0:(peaks136[src-1]*(gain+1))>>6;
    if(y>32767)y=32767;
    int d=y-x->y;
    if(d>=0)x->step=((v[1]>>8)&127)*3;
    else if(x->step>0){--x->step;return;}
    unsigned j=(v[d>=0?0:4]>>8)&127;
    unsigned k=coeff136[j];
    if(d>0)x->y+=(d*k+32767)>>15;
    if(d<0)x->y-=((-d)*k+32767)>>15;
}
/* Audio IRQ owns all mutable state. No calls to voice assignment, and no
   reference to the voice mirror. Store the event's lock values by value. */
#define FXGRID146 ((int(*)(void*,u32,u16*,int,int,int,int))0x46aceb58u)
#define FXSTATE146 ((Fx146 *)0x46adb634u)
/* List end at 1636. Slides use 1600..1611. The mask and values are copied
   into the appropriate voice/BUS when the event actually reaches the ISR. */
typedef struct { u32 mask,track; u16 value[8]; } Fx146;
static inline unsigned fxindex146(unsigned m,unsigned pos){
    static const u8 order[]={0,2,3,6,1,5,4,7};
    static const u8 pulse[]={10,12,11,15,14,0,0,8};
    if(!m)return pulse[pos];
    return m==8?order[pos]:pos;
}
static inline int top146(unsigned m,unsigned pos){
    if(!m)return pos==4?1:pos==7?7:pos<4?127:-1;
    if(m==1)return pos==0?126:pos==1?1:pos==3?127:-1;
    return m>8||m==5?-1:(int)limit100(m,pos);
}
static inline unsigned read146(const u16 *v,unsigned m,unsigned pos){
    if(!m)return (v[fxindex146(0,pos)]>>8)&127;
    if(m==1)return pos==1?((v[13]>>7)&1):pos==0?v[13]&127:(v[13]>>8)&127;
    return knob100(v,fxindex146(m,pos));
}
static void put146(u16 *v,unsigned m,unsigned pos,unsigned n){
    int top=top146(m,pos);
    if(top<0 || n>(unsigned)top)return;
    if(!m){v[fxindex146(0,pos)]=n<<8;return;}
    if(m==1){
        if(!pos)v[13]=(v[13]&0xff80)|n;
        else if(pos==1)v[13]=(v[13]&0xff7f)|(n<<7);
        else v[13]=(v[13]&0x80ff)|(n<<8);
        return;
    }
    unsigned lane=lane100(fxindex146(m,pos));
    v[lane]=(v[lane]&0xff00)|n;
}
static void apply146(u16 *v,const Fx146 *r){
    unsigned m=machine100(v[13]);
    for(unsigned i=0;i<8;i++)if((r->mask>>i)&1){
        unsigned raw=r->value[i];
        if((raw>>8)==m)put146(v,m,i,raw&255);
    }
}

typedef struct {int y,phase,step;u32 wait;} Contour145;
typedef struct {u32 phase,age,rng,distance;int sample,held,latch;u32 done;} Lfo145;
typedef struct {
    u32 kit,pattern,amp,filter,hit,mask[4],last,mode;
    u16 locked[128],param[101],extra[20];
    Fx146 fx;
    Contour145 a,f,e;
    Lfo145 lfo[3];
    unsigned char note,velocity,source;
    int followerHold;
    u16 perfSend[2];
} Group145;
static Group145 gr145[16];
static u32 epoch145;
static inline void clearlocks145(Group145 *g){
    g->fx.mask=0;
    g->mask[0]=g->mask[1]=g->mask[2]=g->mask[3]=0;
}
static void init145(Group145 *g,u32 kit,u32 pat,unsigned t){
    g->kit=kit;g->pattern=pat;g->amp=g->filter=g->hit=g->mode=0;
    clearlocks145(g);
    g->a.y=g->a.phase=g->f.y=g->f.phase=g->e.y=g->e.phase=0;
    g->perfSend[0]=g->perfSend[1]=0;
    g->source=0;g->followerHold=0;g->note=60;g->velocity=100;
    for(unsigned j=0;j<3;j++){
        Lfo145 *l=g->lfo+j;
        l->phase=l->age=l->done=l->distance=0;l->sample=l->held=l->latch=0;
        l->rng=0xa674f183u^(1234123u*t+j*99999u);
    }
    g->last=epoch145;
}
static inline unsigned valid145(u32 a,unsigned n){
    return a>=0x40000400u&&a<0x47000000u-n;
}
static void lock145(Group145 *g,const u8 *p){
    if(!valid145((u32)p,1636))return;
    unsigned n=((const u32 *)p)[2];
    if(n>101)return;
    const u32 *ext=(const u32*)(p+1600);
    if((ext[0]>>8)==(0x534c00u+(unsigned)(g-gr145)) && ext[3] && ext[3]<=255){
        for(unsigned j=0;j<8;j++)if(ext[3]&(1u<<j))g->fx.value[j]=((const u16*)(p+1616))[j];
        g->fx.mask|=ext[3];
    }
    p+=20;
    for(unsigned j=0;j<n;j++,p+=8){
        unsigned k=(p[0]<<8)|p[1];
        if(!k||k>=128)continue;
        g->locked[k]=(p[2]<<8)|p[3];
        g->mask[k>>5]|=1u<<(k&31);
    }
}
/* Input record and gate lengths are the same ones used at 40026566 and
   40026a7a. Skip only BUS events, including extra notes of a chord. */
int classify145(const u32 *ev){
    unsigned t=ev[4],kit=*(volatile u32 *)0x800052a0u;
    if(t>=16||!valid145(kit,52+16*1163))return 0;
    const u8 *s=(const u8 *)(kit+52+t*1163);
    if(s[222]!=19)return 0;
    u32 pat=*(volatile u32 *)0x42c5a9a0u;
    Group145 *g=gr145+t;
    if(g->kit!=kit||g->pattern!=pat||epoch145-g->last>1)init145(g,kit,pat,t);
    g->last=epoch145;
    const u8 *n=(const u8 *)(ev+9);
    if((int)ev[8]>=0){
        if(ev[8]>=8192||!valid145(ev[7],6*(ev[8]+1)))return 1;
        n=(const u8 *)(ev[7]+6*ev[8]);
    }
    unsigned flags=ev[14];
    if(ev[1]!=1){g->amp=g->filter=1;return 1;}
    unsigned note=(flags&128)&&n[0]<128;
    if(note)clearlocks145(g);
    lock145(g,(const u8 *)ev[21]);
    unsigned len=n[4]<128?n[4]:(s[1153]&127);
    unsigned ticks=((const u32 *)0x401d88d8u)[len];
    if(note){
        g->amp=ticks?ticks:0xffffffffu;g->hit|=1;g->note=n[2]&127;
        g->velocity=n[3]<128?n[3]:(s[1152]&127);
    }
    if(flags&512){g->filter=ticks?ticks:0xffffffffu;g->hit|=2;}
    if(flags&1024)g->hit|=4;
    return 1;
}
static inline int clamp145(int x){return x<0?0:x>32512?32512:x;}
static int countdown145(u32 *a,unsigned delta){
    if(!*a||*a==0xffffffffu)return 0;
    if(*a>delta){*a-=delta;return 0;}
    *a=0;return 1;
}
/* Control period 32/48000. Linear attack, exponential decay and release.
   The DSP interpolates level between consecutive control points. */
static int contour145(Contour145 *a,int on,int off,unsigned delay,unsigned atk,unsigned hold,unsigned dec,unsigned sus,unsigned rel,int reset,int ahd){
    if(on){
        if(reset)a->y=0;
        a->phase=1;a->wait=delay?time_of(delay):0;
        a->step=1+(32767-a->y)/time_of(atk);
    }else if(off&&a->phase){
        if(!ahd)a->phase=5;
        else if(hold>=32512){a->wait=0;if(a->phase<4)a->phase=3;}
    }
    switch(a->phase){
    case 1:
        if(a->wait){a->wait--;break;}
        if(!atk)a->y=32767;
        else a->y+=a->step;
        if(a->y>=32767){
            a->y=32767;a->phase=ahd?2:3;
            a->wait=hold>=32512?0xffffffffu:hold?(unsigned)time_of(hold):0;
        }
        break;
    case 2:
        if(a->wait!=0xffffffffu && (!a->wait||!--a->wait))a->phase=3;
        break;
    case 3:{
        int dest=ahd?0:((sus*32767u)/32512u);
        if(dec>=32512&&dest<a->y)break;
        if(a->y>dest)a->y-=1+5*(a->y-dest)/time_of(dec);
        if(a->y<=dest){a->y=dest;a->phase=ahd?0:4;}
        break;}
    case 4:a->y=sus*32767u/32512u;break;
    case 5:
        if(rel>=32512)break;
        a->y-=1+5*a->y/time_of(rel);
        if(a->y<=0||!rel)a->y=a->phase=0;
    }
    return a->y;
}
static inline unsigned get145(Group145 *g,const u8 *s,unsigned k){
    if(g->mask[k>>5]&(1u<<(k&31)))return g->locked[k];
    return (s[20+k*2]<<8)|s[21+k*2];
}
static inline void mod145(u16 *p,u16 *v,unsigned k,int d){
    if(k>=101&&k<=127){target105(v,k,d);return;}
    if(k&&k<100)p[k]=clamp145((int)p[k]+d);
}
static void lfo145(Group145 *g,unsigned j,unsigned bpm,unsigned trig){
    u16 *p=g->param,*l=p+1+j*8;
    unsigned dst=l[3]>>8;
    int depth=(int)l[7]-16384;
    if(!dst||!depth||dst>127)return;
    Lfo145 *x=g->lfo+j;
    unsigned mode=l[6]>>8,wave=l[4]>>8,mult=(l[1]>>8)%24;
    if(trig){
        if(mode==2)x->latch=x->sample;
        else if(mode){x->phase=(u32)(l[5]&0x7fff)<<17;x->done=x->distance=0;}
        x->age=0;
    }
    if(mode<3)x->done=0;
    if(x->done){mod145(p,g->extra,dst,(x->sample*depth)>>14);return;}
    int speed=(int)l[0]-16384;
    unsigned base=mult>=12?14400:bpm;
    /* At SPD 64, multiplier x1 covers four bars. */
    unsigned inc=((base*3977u)>>10)*(unsigned)(speed<0?-speed:speed)/2560u;
    inc<<=mult%12;
    unsigned prior=x->phase;
    x->phase+=speed<0?-inc:inc;
    unsigned phase=x->phase>>16;
    int y=0;
    if(wave==0||wave==1){
        int a=(int)((phase+16384)&65535)-32768;
        y=32767-2*(a<0?-a:a);
        if(wave==1)y=(y*(65535-(y<0?-y:y)))>>15;
    }else if(wave==2)y=phase<32768?32767:-32767;
    else if(wave==3)y=32767-(int)phase;
    else if(wave==4)y=(int)phase-32768;
    else if(wave==5){int z=32767-(int)(phase>>1);y=(z*z)>>15;}
    else{
        if(!x->age||(speed<0?prior<x->phase:prior>x->phase)){
            unsigned z=x->rng;z^=z<<13;z^=z>>17;z^=z<<5;x->rng=z;x->held=(int)(z>>16)-32768;
        }
        int slew=(l[5]>>8)&127;
        y=slew?x->sample+(x->held-x->sample)/(1+slew):x->held;
    }
    if(mode>=3){
        unsigned span=mode==4?0x80000000u:0xffffffffu;
        if(inc>=span-x->distance){x->done=1;y=0;}
        else x->distance+=inc;
    }
    x->sample=y;
    if(mode==2)y=x->latch;
    int fade=(l[2]>>8)-64;
    if(fade){
        unsigned len=time_of((fade<0?-fade:fade)*508);
        int amount=x->age>=len?32767:(x->age<<15)/len;
        y=(y*(fade>0?32767-amount:amount))>>15;
    }
    if(x->age<65535)++x->age;
    mod145(p,g->extra,dst,(y*depth)>>14);
}
static inline void applylock145(u16 *v,unsigned k,u16 a){
    if(k<109)v[k-101]=a;
    else if(k<=116&&machine100(v[13])==0)v[k-101]=a;
    else if(k>=120&&machine100(v[13])>=2){
        unsigned j=lane100(k-120);
        v[j]=(v[j]&0xff00)|((a>>8)&127);
    }else if(machine100(v[13])==1){
        if(k==117)v[13]=(v[13]&0xff00)|((a>>8)&127);
        if(k==119)v[13]=(v[13]&0x80ff)|(a&0x7f00);
    }
}
/* Source can start on an odd address. Copy bytewise, expanding a mask
   only if there are active locks. Destination stays aligned. */
static inline void params145(Group145 *g,const u8 *s,unsigned a,unsigned b){
    u8 *out=(u8 *)(g->param+a);
    const u8 *q=s+20+2*a;
    for(unsigned k=a;k<b;k++){*out++=*q++;*out++=*q++;}
    unsigned bits=g->mask[a>>5]>>(a&31);
    for(unsigned k=a;bits&&k<b;k++,bits>>=1)if(bits&1)g->param[k]=g->locked[k];
}
static void resolve145(Group145 *g,const u8 *s,unsigned t,u32 gated,u32 bpm){
    u16 *p=g->param,*v=g->extra;
    unsigned hit=g->hit;
    if(*(volatile u32 *)0x4058e550u==2){
        g->a.phase=g->f.phase=g->e.phase=g->a.y=g->f.y=g->e.y=0;
        g->amp=g->filter=hit=g->hit=0;clearlocks145(g);
    }
    if(!gated&&g->mode&&!hit){clearlocks145(g);g->amp=g->filter=0;g->a.phase=g->a.y=g->f.phase=g->f.y=0;}
    g->mode=gated;
    /* Only copy the fields the group uses. No mirror changes in a voice. */
    params145(g,s,1,25);
    p[38]=s[94]==0x39&&s[95]==0x47?get145(g,s,38):16384;
    p[43]=get145(g,s,43);
    params145(g,s,65,96);params145(g,s,96,100);
    u16 *base=ext_find((u32)s);copy105(v,base?base:ext_default);
    if(g->mask[3]&0xffffffe0u)for(unsigned k=101;k<128;k++)
        if(g->mask[3]&(1u<<(k-96)))applylock145(v,k,g->locked[k]);
    if(g->fx.mask)apply146(v,&g->fx);
    unsigned ao=countdown145(&g->amp,bpm),fo=countdown145(&g->filter,bpm);
    if(g->amp==0xffffffffu&&(hit&1))ao=0;
    if(v[3]&&v[7]!=16384&&g->e.y&&(v[3]>>8)<=24&&!cycle105(p,v[3]>>8))
        mod145(p,v,v[3]>>8,(g->e.y*(v[7]-16384))>>14);
    for(int j=2;j>=0;j--)lfo145(g,(unsigned)j,bpm,hit&4);
    unsigned src=v[6]&31;
    if(v[3]&&v[7]!=16384){
        if(src&&src<=16){
            if(src!=g->source||((hit&1)&&v[5]))g->e.y=g->followerHold=0;
            int y=age136>=32?0:(peaks136[src-1]*(((v[2]>>8)&127)+1))>>6;
            int d=(y>32767?32767:y)-g->e.y;
            int c=d>=0?coeff136[(v[0]>>8)&127]:coeff136[(v[4]>>8)&127];
            if(d>=0){g->followerHold=((v[1]>>8)&127)*3;g->e.y+=(d*c+32767)>>15;}
            else if(g->followerHold>0)--g->followerHold;
            else g->e.y-=((-d)*c+32767)>>15;
            g->e.phase=0;
        }else contour145(&g->e,hit&1,ao,0,v[0],0,v[1],v[2]&32512,v[4],v[5],0);
        if((v[3]>>8)>24)mod145(p,v,v[3]>>8,(g->e.y*(v[7]-16384))>>14);
    }else g->e.phase=g->e.y=0;
    g->source=src;
    if(UI77->page&&(UI77->tracks&(1u<<t))){
        int d=UI77->v[1]*440;
        if(d){p[83]=tail77(p[83],d);p[85]=tail77(p[85],d);}
    }
    /* Match the voice slew on both takeover and release. Always read the
       base send *after* resolving the track's locks and modulation. */
    unsigned selected=UI77->page&&(UI77->tracks&(1u<<t));
    for(unsigned j=0;j<2;j++){
        int target=selected?258*UI77->v[2+j]:0;
        if(target!=g->perfSend[j])g->perfSend[j]=move77(g->perfSend[j],target,1280);
        if(g->perfSend[j])p[86+j]=send77(p[86+j],g->perfSend[j]);
    }
    if(s[223]!=7&&(g->f.phase||(hit&2)||p[79])){
        unsigned damp=s[223]==6;
        int y=contour145(&g->f,hit&2,fo,damp?0:p[70],p[71],0,p[72],p[73]&32512,p[74],p[75],0);
        int tracking=((int)g->note-60)*(int)p[79]/100;
        p[67]=clamp145((int)p[67]+tracking+((y*((int)p[69]-16384))>>14));
    }
    if(gated){
        int y=contour145(&g->a,hit&1,ao,p[80],p[81],p[82],p[83],p[84]&32512,p[85],p[92],p[91]<256);
        p[90]=((u32)p[90]*y+16383u)/32767u;
    }
}
/* Continuous and triggered returns share the same track processor. */
#define GROUP144 ((volatile u32 *)0x4689f200u)
static Pulse gate144[16];
static u32 owned144,kit144;
static unsigned controls144(u32 kit,unsigned mask,unsigned mute){
    volatile u32 *p=GROUP144;
    if(!mask&&!owned144)return 0;
    u32 taking=0,count=0,pat=X136->seq;
    u32 tempo=((volatile u16 *)FRAME)[108];
    if(tempo<1200||tempo>48000)tempo=14400;
    p[0]++;
    for(unsigned t=0;t<16 && count<4;t++){
        if(!(mask&(1u<<t)))continue;
        const u8 *s=(const u8 *)(kit+52+t*1163);
        if(s[222]!=19)continue;
        unsigned src=group138_allow(kit,t,group138_extra(s)|(1u<<(s[84]>>3)));
        if(!src)continue;
        volatile u32 *r=p+2+count*24;
        Group145 *g=gr145+t;
        if(g->kit!=kit||g->pattern!=pat||epoch145-g->last>1)init145(g,kit,pat,t);
        g->last=epoch145;
        resolve145(g,s,t,X136->gated&(1u<<t),tempo);
        u16 *d=g->param,*v=g->extra;
        unsigned gain=d[38]>>8,level=signed136(kit+20,t)>>8,pan=d[89]>>8;
        if(pan>127)pan=127;
        unsigned m=machine100(v[13]);
        unsigned vol=(mute&(1u<<t))?0:(((level>127?127:level)*(unsigned)d[90]+128)>>8);
        if(!m&&v[15]){
            u16 x=vol;
            pulse144(&gate144[t],v,((g->hit&1)&&v[14])||kit144!=kit||!(owned144&(1u<<t)),&x);
            vol=x;
        }else gate144[t].gain=0;
        r[0]=src;r[1]=t;r[2]=gain;r[3]=d[43]>>8;
        r[4]=vol*(pan>64?127-pan:63)/63;
        r[5]=vol*(pan<64?pan:64)/64;
        r[6]=s[223]&15;r[7]=(d[67]>>8)&127;r[8]=(d[68]>>8)&127;
        r[9]=(d[76]&0x7f00)|((d[77]>>8)&127)|((d[78]&256)?128:0);r[10]=m;
        for(unsigned k=0;k<8;k++)r[11+k]=m>=2&&m!=5?knob100(v,k):0;
        if(m==1)r[11]=v[13];
        if(m==3){
            unsigned len=blocks100(r[11],r[15]);
            r[11]=len&255;r[15]=len>>8;
        }
        if(m==7){
            unsigned a=r[11],z=12+(a*a*14400u)/16129;
            if(r[15]){
                static const u8 grid[]={3,6,8,12,16,24,32,48,64,72,96,144};
                unsigned bpm=((volatile u16 *)FRAME)[108];
                if(bpm<1200||bpm>48000)bpm=14400;
                z=(900000u*grid[(a*12)>>7]+bpm/2)/bpm;
            }
            if(z>16383)z=16383;
            r[11]=z&127;r[15]=z>>7;
        }
        r[19]=((d[86]>>8)&127)|(d[95]&0x7f00)|((d[97]&256)?128:0);
        r[20]=((d[87]>>8)&127)|(d[96]&0x7f00);
        r[21]=((d[88]>>8)&127)|(d[98]&0x7f00)|((d[99]&256)?128:0);
        r[22]=(d[66]>>8)&127;
        r[23]=((d[65]>>8)&127)|(d[70]&0x7f00);
        if(r[6]==7){
            r[2]|=d[69]&0x7f00;r[3]|=d[71]&0x7f00;
            r[8]|=d[72]&0x7f00;r[22]|=d[73]&0x7f00;r[23]=(r[23]&127)|(d[74]&0x7f00);
        }
        g->hit=0;
        if(UI77->page&&(UI77->tracks&(1u<<t)))postSources148|=src;
        taking|=1u<<t;count++;
    }
    p[1]=count;owned144=taking;kit144=kit;
    p[0]++;
    return taking;
}

static void bus_prepare136(void){
    unsigned mask=X136->valid;
    ++epoch145;
    postSources148=0;
    if(!mask&&!owned144)return;
    u32 kit=*(volatile u32 *)0x800052a0u,pat=*(volatile u32 *)0x42c5a9a0u;
    if(!valid145(kit,52+16*1163)||kit!=X136->kit||pat!=X136->seq||!seq136||age136>=32)mask=0;
    u32 mute=*(volatile u32 *)0x80005218u,solo=*(volatile u32 *)0x8000521cu;
    controls144(kit,mask,solo?~solo:mute);
}
static inline void bus_finish136(void){}
void env_tick(void){
    refresh136();bus_prepare136();
    u32 previous140=0;
    u16 *row140=0;
    u32 twvoices=0; int on=*(u16 *)(FRAME+34),off=*(u16 *)(FRAME+36);
    for(int i=0;i<16;i++){
        u16 *lane=(u16 *)(FRAME+298+146*i);
        spread140[i]=0;
        if(right136&(1u<<i))continue;
        Voice *x=voice+i;u32 a=held136[i]?held136[i]:SOUND(i);
        /* Live and lock values use unsigned Q8.8 like PAN. Zero is reserved
           for empty/unassigned tracks. Center it before the link conversion. */
        if(a && *lane && *lane<=32512){
            int v143=(*lane>>8)-64;
            spread140[i]=(v143< -63?-63:v143)&127;
        }
        *lane=0;
        if(a && ((const u8 *)a)[222]==6)op4_page6(i,(const u8 *)a); else if(a && ((const u8 *)a)[222]==15)twvoices|=1u<<i;
        if(!ext_live && !(live105&(1u<<i))){tx100[i].kind=0;continue;}
        if(a!=previous140){row140=a?ext_find(a):0;previous140=a;}
        u16 *v=row140;
        u16 tmp[20];
        Fx146 *f146=FXSTATE146+i;
        if(f146->mask && v && f146->track==((volatile u32*)0x80005308u)[i]){
            copy105(tmp,v);v=tmp;apply146(v,f146);
        }
        int active=a && (live105&(1u<<i));
        if(active){
            if(v!=tmp){copy105(tmp,v?v:ext_default);v=tmp;}
            Routed105 *r=routed105+i;
            for(int j=2;j>=0;j--)if(r->slot[j])target105(v,r->slot[j],r->amount[j]);
        }
        int fresh=a!=x->sound;
        if(!v||fresh){x->sound=a;x->stage=x->y=0;}
        if(!v){tx100[i].kind=0;pulses[i].gain=0;continue;}
        if(!v[3] || v[7]==16384){
            x->y=x->stage=0;
            goto pulse;
        }
        unsigned source=v[6]&31;
        if(source&&source<=16){
            if(fresh)x->step=0;
            follower136(i,x,v,source,on&(1<<i));
            x->stage=0;
        }else{
        if(input136[i]){input136[i]=0;x->stage=x->y=0;}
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
        }
        int slot=v[3]>>8;
        if(slot>=109 && slot<=127 && x->y){
            if(v!=tmp){copy105(tmp,v);v=tmp;}
            target105(v,slot,(x->y*(v[7]-16384))>>14);
            goto pulse;
        }
        if(!x->y||v[7]==16384||slot<25||slot>99||slot==93||slot==94)goto pulse;
        u16 *p=(u16 *)(FRAME+146*i+168+2*slot-(slot>=95?4:0));
        if(slot==65){int p143=((int)(spread140[i]^64)-64)*256+((x->y*(v[7]-16384))>>14);
                      spread140[i]=(p143>16128?63:p143< -16128?-63:p143>>8)&127;goto pulse;}
        *p=apply(a,slot,*p,(x->y*(v[7]-16384))>>14);
pulse:
        /* Gate the final AMP volume, including a possible MOD destination. */
        if(v[13]==0x2000){pulses[i].gain=0;tx100[i].kind=0;continue;}
        if(machine100(v[13])<2)tx100[i].kind=0;
        if(v[13]&0x8000){
            *(u16 *)(FRAME+298+146*i)=v[13];
            pulses[i].gain=0;
        }else if(machine100(v[13])>=2){
            txfx100(i,v,a);pulses[i].gain=0;
        }else if(v[15])pulse_tick(i,v,on&(1<<i),fresh);
        else pulses[i].gain=0;
    }
    if(twvoices)twin_hits112(twvoices,(u32)on);
    live105=0;
    perform77();bus_finish136();
    unsigned changes=0;
    for(unsigned i=0;i<16;i++)if(sent140[i]!=spread140[i])changes|=1u<<i;
    changed140=changes;
}
/* Same cell call and ADSR renderer as the FLTR view (0x4006eb18, 0x4006ec40).
   Widget records for A-D and E are bound to FLTR's 45..48 and 50.
   G/H use the MOD destination and depth rows. Keep original Q8.8 words. */
typedef void (*Cell)(void *,void *,int,int,int,int,int,int,int,int,int);
typedef void (*Graph)(void *,void *,int,int,int,int,int,int,int);
typedef int (*Select)(void *,int);
typedef int (*Get)(void *,int,u8 *);
extern void labels137(unsigned);
/* UI-only words in the second half of the reserved 128-byte meter mailbox.
   Written and read on the display task. Audio publishes level[] as before. */
typedef struct {u32 shown,source,height,at,stamp,deadline,peak;} FDisplay137;
#define FD137 ((volatile FDisplay137 *)0x4689f040u)
#define T137 (*(volatile u32*)0x4058e8d4u)
static inline u32 bars137(u32 v){
    /* Piecewise display scale. Preserve low-level activity without floating point. */
    return v>=16384?7+((v-16384)>>13):v>=4096?4+((v-4096)>>12):
           v>=512?2+((v-512)>>11):v>=64;
}
static void line69(void *,int,int,int,int,int);
static const char *number69(char *,int);
#define STR136(c,x,y,v) ((void (*)(void *,u32,int,int,int,int,const char *,const char *,...))0x40115668u)(c,0x40291760u,x,y,1,0,0,"%s",v)
static void src_draw136(void *c,int n,int lock){
    char s[6]={'T',0,0,0};number69(s+1,n);
    STR136(c,59,0,"SRC");
    line69(c,50,7,19,1,0);line69(c,50,23,19,1,0);
    line69(c,49,8,1,15,0);line69(c,69,8,1,15,0);
    STR136(c,59,13,n?s:"ENV");
    if(lock)line69(c,49,0,21,8,1);
}
/* Use the same physical columns and the same focus, numeric and lock cells as FLTR.
   All graph pixels fit in one 32-bit canvas word per screen column. */
static inline void set137(u32 *p,int step,int x,int y){p[x*step]|=0x80000000u>>(y-32);}
static void mark137(u32 *p,int step,int x,int y){
    u32 bit=0x80000000u>>(y-32),edge=(bit<<1)|(bit>>1),solid=edge|bit;
    p[(x-1)*step]|=solid;p[(x+1)*step]|=solid;
    p[x*step]=(p[x*step]|edge)&~bit;
}
static void segment137(u32 *p,int step,int start,int end,int h,int up){
    int dx=end-start,x=start,y=up?35:35+h,dy=up?1:-1,err=dx-h;
    for(;;){
        set137(p,step,x,y);
        if(x==end && y==(up?35+h:35))return;
        int e=2*err;
        if(e>-h){err-=h;++x;}
        if(e<dx){err+=dx;y+=dy;}
    }
}
static void follow_draw136(void *c,const int *a,int src){
    u32 *o=c;int step=o[3];
    if(!o[4]||o[1]!=128||o[2]<54||step!=2)return;
    u32 *p=(u32 *)o[4]+1;
    int atk=((unsigned)a[0]>>8)&127,hold=((unsigned)a[1]>>8)&127;
    int sns=((unsigned)a[2]>>8)&127,rel=((unsigned)a[3]>>8)&127;
    /* AHR time diagram with a fixed minimum separation between handles.
       Scale the three segments together and leave room for a silent tail. */
    int sum=atk+hold+rel+48;
    int a1=29+(62*atk+sum/2)/sum;
    int a2=a1+10+(62*hold+sum/2)/sum;
    int a3=a2+6+(62*rel+sum/2)/sum;
    int h=5+((sns*11)>>7);
    for(int i=0;i<2;++i){
        int x=i?a2:a1;
        for(int yy=35;yy<=51;yy+=2)set137(p,step,x,yy);
    }
    segment137(p,step,23,a1,h,1);
    for(int x=a1;x<=a2;x++)set137(p,step,x,35+h);
    segment137(p,step,a2,a3,h,0);
    for(int x=a3;x<=109;x++)set137(p,step,x,35);
    mark137(p,step,23,35);mark137(p,step,a1,35+h);
    mark137(p,step,a2,35+h);mark137(p,step,a3,35);
    /* Meter is the input peak, not a second gain knob. */
    volatile FDisplay137 *m=FD137;
    u32 now=T137,peak=age136<32?peaks136[src-1]:0;
    if(m->source==(u32)src && now-m->at<225u && m->peak>peak)peak=m->peak;
    u32 height=bars137(peak);
    m->source=src;m->at=now;m->stamp=X136->stamp;m->deadline=now;m->height=height;m->peak=0;m->shown=1;
    for(int y=35;y<=50;y++){set137(p,step,114,y);set137(p,step,122,y);}
    for(int x=115;x<122;x++){set137(p,step,x,34);set137(p,step,x,51);}
    for(unsigned j=0;j<height;j++)for(int x=116;x<=120;x++)set137(p,step,x,36+j*2);
}

void env_draw(void *view,void *c){
    static const int ids[]={321,322,323,325,327,328,324,329};
    u32 *vt=*(u32 **)view;
    void *focus=(u8 *)view+148;
    int adsr[4];u8 hint=0;
    int source=(((Get)0x4006538e)(view,328,&hint)>>8)&31;
    if(source>16)source=0;
    labels137(source);
    for(int col=0;col<4;col++)for(int row=0;row<2;row++){
        int i=col+4*row,id=ids[i],x=24+26*col,y=row?0:27;
        if(i==5){src_draw136(c,source,hint);continue;}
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
    if(source)follow_draw136(c,adsr,source);
    else ((Graph)0x400654ac)(view,c,0,0,0,adsr[0],adsr[1],adsr[2],adsr[3]);
    ((void(*)(void *,void *,int))vt[184/4])(view,c,0);
    ((void(*)(void *,void *,int,int,int))0x4006598a)(view,c,4,3,7);
}

#include "panels69.inc"
