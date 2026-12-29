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
