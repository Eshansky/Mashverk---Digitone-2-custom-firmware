/* One-way UI -> control frame, after MOD envelope and Pulse Gate. */
typedef struct {u32 page, tracks, held[2];int last,v[8];} LivePanel;
#define UI77 ((volatile LivePanel *)LIVE_UI)
#define OWNER77 ((volatile u32 *)0x80005308u)
static u32 route77,group77;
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
        if(a[0]!=dub)a[0]=move77(a[0],dub,1280);
        if(a[1]!=wash)a[1]=move77(a[1],wash,1280);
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
