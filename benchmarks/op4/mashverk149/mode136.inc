typedef const volatile u8 *Reader;
static inline u32 word(Reader a){return (a[0]<<8)|a[1];}
enum {INVALID=0, THRU=1, GATED=2};
static u32 mode136(u32 tr){
    u32 address=*(volatile u32 *)0x42c5a9a0u;
    if(tr>=16||address<0x40000400u||address>0x46800000u-122478u)return INVALID;
    Reader pat=(Reader)address, track=pat+1701*tr;
    u32 steps=word(pat[122201]?track+1164:pat+122196);
    if(steps==0||steps>128)return INVALID;
    Reader heads=pat+76368+256*tr;
    u32 result=THRU;
    for(u32 i=0;i<steps;i++){
        if(!(track[2*i+1]&1))continue;
        u32 first=word(heads+i*2);
        if(first==65535)continue;
        if(first>=8192)return INVALID;
        Reader n=pat+27216+first*6;
        if(n[0]!=tr||n[1]!=i)return INVALID;
        result=GATED;break;
    }
    return address==*(volatile u32 *)0x42c5a9a0u?result:INVALID;
}


static void scan136(void){
    u32 kit=*(volatile u32 *)0x800052a0u,pat=*(volatile u32 *)0x42c5a9a0u;
    u32 thru=0,gated=0,count144=0;
    if(kit>=0x40000400u&&kit<=0x46800000u-52u-16u*1163u){
        for(u32 t=0;t<16;t++){
            if(*(volatile u8 *)(kit+52+1163*t+222)!=19)continue;
            if(++count144>4)break;
            u32 m=mode136(t);
            if(m==THRU)thru|=1u<<t;
            if(m==GATED)gated|=1u<<t;
        }
    }
    if(pat!=*(volatile u32 *)0x42c5a9a0u||kit!=*(volatile u32 *)0x800052a0u)return;
    X136->seq=pat;X136->kit=kit;X136->thru=thru;X136->gated=gated;
    X136->valid=thru|gated;
}
