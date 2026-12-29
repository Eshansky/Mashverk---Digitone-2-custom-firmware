#include "exchange136.h"
typedef struct {u32 slots,kit,pattern,inputs;u8 left,right,mode,src;} Bus136;
static Bus136 buses136[16];
static u32 last136,seq136,age136;
static unsigned short peaks136[16];
static u32 signed136(u32 a,unsigned j){
    const u8 *p=(const u8 *)(a+2*j);
    return ((u32)p[0]<<8)|p[1];
}
static unsigned idle136(u32 mask){
    unsigned n=16;
    while(n && !(mask&(1u<<(n-1))))--n;
    return n?n-1:16;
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
/*144*/
static void bus_prepare136(void){
    u16 *f=(u16 *)FRAME;
    u32 mask=X136->valid,old=last136;
    if(!mask&&!old&&!owned144)return;
    u32 kit=*(volatile u32 *)0x800052a0u,pat=*(volatile u32 *)0x42c5a9a0u;
    if(kit<0x40000400u||kit>0x46800000u-52-16*1163||kit!=X136->kit||
       pat!=X136->seq||!seq136||age136>=32)mask=0;
    u32 gate=X136->gated,used=0,now=0,on=f[17],off=f[18];
    u32 mute144=*(volatile u32 *)0x80005218u,solo144=*(volatile u32 *)0x8000521cu;
    controls144(kit,mask&~gate,solo144?~solo144:mute144);
    mask&=gate;
    if(!mask&&!old){right136=0;return;}
    u32 forbid=(X136->busy&~old)|on|off|f[19]|f[20];
    volatile u32 own[16];
    u32 native=0;
    right136=0;
    for(unsigned i=0;i<16;i++){
        held136[i]=0;own[i]=0;
        u32 bit=1u<<i,t=f[1325+i];
        if(*(volatile u32 *)(0x80005220u+4*i))forbid|=bit;
        if(t>=16||f[74+i]!=19)continue;
        native|=bit;
        if((mask&(1u<<t)) && (on&bit || (!own[t] && (forbid&bit))))own[t]=i+1;
    }
    u32 mutes=*(volatile u32 *)0x80005218u;
    u32 solo=*(volatile u32 *)0x8000521cu;
    if(solo)mutes=~solo;
    /* Existing pairs get first refusal. The native allocator always wins. */
    u32 free=65535u&~forbid;
    for(unsigned pass=0;pass<2;pass++)for(unsigned t=0;t<16;t++){
        u32 bit=1u<<t;
        Bus136 *x=buses136+t;
        if((pass==0)!=!!x->slots)continue;
        if(!(mask&bit)){x->slots=0;continue;}
        u32 a=kit+52+t*1163;
        const u8 *s=(const u8 *)a;
        if(s[222]!=19){x->slots=0;continue;}
        unsigned n=own[t]?own[t]-1:16,mode=(gate&bit)?2:1;
        int live=n<16;
        unsigned l=live?n:(x->slots&&(free&(1u<<x->left))?x->left:idle136(free));
        if(l>=16){x->slots=0;continue;}
        u32 L=1u<<l;
        u32 spare=free&~L;
        unsigned r=x->slots&&(spare&(1u<<x->right))?x->right:idle136(spare);
        if(r>=16){x->slots=0;continue;}
        u32 R=1u<<r,both=L|R;
        u16 *p=f+84+73*l;
        u32 src=signed136(a+20,32)>>11;
        u32 inputs=group138_allow(kit,t,group138_extra(s)|(src<16?(1u<<src):0));
        if(!inputs){x->slots=0;continue;}
        if(src>=16 || !(inputs&(1u<<src)))src=idle136(inputs);
        x->inputs=inputs;
        int change=x->slots!=both||x->left!=l||x->mode!=mode||x->kit!=kit||x->pattern!=pat;
        if(!live){
            f[1+l]=60<<8;f[26+l]=100<<8;f[42+l]=s[224];
            f[58+l]=signed136(kit+20,t);f[74+l]=19;f[90+l]=s[223];f[1325+l]=t;
            for(unsigned j=25;j<=97;j++)p[j]=signed136(a+20,j+(j>=93?2:0));
            p[65]=0;
            held136[l]=a;
        }
        if(change){tx100[l].kind=0;pulses[l].gain=0;voice[l].sound=0;}
        /* Leave the source audible when no pair can be assigned. Mute
           applies to the return only; direct routing belongs to the BUS. */
        f[22]|=inputs;
        if(mutes&bit)f[58+l]=0;
        if(mode==1){
            p[81]=p[83]=p[85]=0;p[82]=p[84]=127<<8;p[91]=256;
            for(int j=17;j<=20;j++)f[j]&=~both;
            if(change)f[17]|=L;
        }else if(change&&!(f[17]&L)){
            p[85]=0;f[18]|=L;f[20]|=L;
        }
        x->kit=kit;x->pattern=pat;x->mode=mode;x->left=l;x->right=r;x->src=src;x->slots=both;
        free&=~both;now|=both;right136|=R;used|=bit;
    }
    for(unsigned i=0;i<16;i++){
        u32 b=1u<<i;
        if(now&b)continue;
        if((native&b)||((old&b)&&!(on&b))){
            f[17]&=~b;f[19]&=~b;f[18]|=b;f[20]|=b;
            f[58+i]=0;f[84+73*i+85]=0;
        }
    }
    last136=now;
    (void)used;
}
static void bus_finish136(void){
    if(!last136)return;
    u16 *f=(u16 *)FRAME;
    for(unsigned t=0;t<16;t++){
        Bus136 *x=buses136+t;
        if(!x->slots)continue;
        u32 l=x->left,r=x->right,L=1u<<l,R=1u<<r;
        u16 *a=f+84+73*l,*b=f+84+73*r;
        for(u32 h=26;h<=90;h+=16)f[h+r]=f[h+l];
        f[1+r]=f[1+l];f[1325+r]=t;
        for(unsigned j=25;j<=97;j++)b[j]=a[j];
        a[32]=b[32]=x->src<<11;
        a[34]=b[34]=x->inputs^(1u<<x->src);
        a[35]=b[35]=0x4752;
        const volatile u8 *s=(const volatile u8 *)(x->kit+52+1163*t);
        a[33]=b[33]=s[94]==0x39&&s[95]==0x47?(a[38]&0x7fff):0x4000;
        a[36]=0xda40|r;b[36]=0xda40|l;
        a[40]=0;b[40]=1<<14;
        unsigned pan=a[89],center=64<<8;
        if(pan>32512)pan=32512;
        if(pan>center)f[58+l]=(u32)f[58+l]*(32512-pan)/(63u<<8);
        if(pan<center)f[58+r]=(u32)f[58+r]*pan/center;
        a[89]=0;b[89]=127<<8;
        for(unsigned h=17;h<=20;h++)f[h]=(f[h]&~R)|((f[h]&L)?R:0);
    }
}
