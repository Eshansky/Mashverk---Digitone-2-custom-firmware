/* A return is indexed by its track and has no synth lane. Only explicit
   sequenced BUS instruments retain the gated voice/envelope implementation. */
#define GROUP144 ((volatile u32 *)0x4689f200u)
static Pulse gate144[16];
static u32 owned144,kit144;
static unsigned param144(const u8 *s,unsigned n){return s[20+2*n]&127;}
static unsigned controls144(u32 kit,unsigned mask,unsigned mute){
    volatile u32 *p=GROUP144;
    if(!mask&&!owned144)return 0;
    u32 taking=0,count=0;
    p[0]++;
    for(unsigned t=0;t<16 && count<4;t++){
        if(!(mask&(1u<<t)))continue;
        const u8 *s=(const u8 *)(kit+52+t*1163);
        if(s[222]!=19)continue;
        unsigned src=group138_allow(kit,t,group138_extra(s)|(1u<<(s[84]>>3)));
        if(!src)continue;
        volatile u32 *r=p+2+count*24;
        unsigned gain=s[94]==0x39&&s[95]==0x47?param144(s,38):64;
        unsigned level=signed136(kit+20,t)>>8, pan=param144(s,89),amp=param144(s,90);
        u16 *v=ext_find((u32)s);
        unsigned m=v?machine100(v[13]):5;
        unsigned vol=(mute&(1u<<t))?0:((level>127?127:level)*amp);
        if(!m&&v[15]){
            u16 x=vol;
            pulse144(&gate144[t],v,kit144!=kit||!(owned144&(1u<<t)),&x);
            vol=x;
        }else gate144[t].gain=0;
        r[0]=src;r[1]=t;r[2]=gain;r[3]=param144(s,43);
        r[4]=vol*(pan>64?127-pan:63)/63;
        r[5]=vol*(pan<64?pan:64)/64;
        r[6]=s[223]&15;r[7]=param144(s,67);r[8]=param144(s,68);
        r[9]=param144(s,65);r[10]=m;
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
        r[19]=param144(s,86);r[20]=param144(s,87);r[21]=param144(s,88);
        r[22]=param144(s,66);r[23]=param144(s,77);
        taking|=1u<<t;count++;
    }
    p[1]=count;owned144=taking;kit144=kit;
    p[0]++;
    return taking;
}
