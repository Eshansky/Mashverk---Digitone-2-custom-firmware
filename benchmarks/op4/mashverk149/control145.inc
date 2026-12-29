/* Audio IRQ owns all mutable state. No calls to voice assignment, and no
   reference to the voice mirror. Store the event's lock values by value. */
typedef struct {int y,phase,step;u32 wait;} Contour145;
typedef struct {u32 phase,age,rng,distance;int sample,held,latch;u32 done;} Lfo145;
typedef struct {
    u32 kit,pattern,amp,filter,hit,mask[4],last,mode;
    u16 locked[128],param[101],extra[20];
    Contour145 a,f,e;
    Lfo145 lfo[3];
    unsigned char note,velocity,source;
    int followerHold;
    u16 perfSend[2];
} Group145;
static Group145 gr145[16];
static u32 epoch145;
static inline void clearlocks145(Group145 *g){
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
