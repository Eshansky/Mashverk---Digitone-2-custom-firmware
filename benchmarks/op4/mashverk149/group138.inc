u32 group138_view PF_DATA=0;
static u32 destination138 PF_DATA=0,draft138 PF_DATA=0,valid138 PF_DATA=0,owner138 PF_DATA=0;
static inline u32 buskit138(void){return *(volatile u32 *)0x800052a0u;}
static u32 current138(void){
    u32 kit=buskit138(),t=*(volatile u8*)0x42431a6cu;
    if(!group138_view||group138_view!=t+1||t>=16||kit<0x40000400u||kit>0x46800000u-52-1163*16||
       *(volatile u8 *)(kit+52+t*1163+222)!=19)return 0;
    return kit+52+1163*t;
}
static u32 shared139 PF_DATA=0,notice139 PF_DATA=0,at139 PF_DATA=0;
static u32 other139(u32 k,u32 member){
    for(unsigned i=0;i<16;i++){
        if(i+1==group138_view)continue;
        const volatile u8 *s=(const volatile u8 *)(k+52+1163*i);
        if(s[222]==19 && ((group138_extra(s)|(1u<<(s[84]>>3)))&member))return i+1;
    }
    return 0;
}
static int edit138(u32 key,int func){
    u32 dst=current138();
    if(destination138 && (dst!=destination138 || owner138!=*(volatile u32 *)0x42c5a9a0u))destination138=0;
    if(!destination138){
        if(!dst||key!=10||func||((int(*)(int))0x4011f7e4)(16))return 0;
        volatile u8 *s=(volatile u8 *)dst;
        owner138=*(volatile u32 *)0x42c5a9a0u;
        valid138=group138_allow(buskit138(),group138_view-1,65535);
        draft138=valid138&(group138_extra(s)|(1u<<(s[84]>>3)));
        shared139=notice139=0;
        for(unsigned i=0;i<16;i++)
            if((valid138&(1u<<i))&&other139(buskit138(),1u<<i))shared139|=1u<<i;
        destination138=dst;
    }else if(key>=25&&key<=40){
        u32 bit=valid138&(1u<<(key-25));
        draft138^=bit;
        notice139=(bit&draft138&shared139)?other139(buskit138(),bit):0;
        at139=PERF_NOW;
    }else if(key==10){
        volatile u8 *s=(volatile u8 *)dst;
        u32 mask=group138_allow(buskit138(),group138_view-1,draft138),t=group138_view-1,p=(s[84]>>3)&15;
        if(!mask)return 1;
        if(!(mask&(1u<<p))){
            u32 ui=((u32(*)(void))0x4018a97au)();
            u32 ps=ui?((u32(*)(u32,u32,u32))0x40041a40u)(ui,207,t):0;
            if(!ps)return 1;
            for(p=0;!(mask&(1u<<p));p++){}
            ((u32(*)(u32,u32,u32,u32,u32,u32,u32))0x40037326u)(ps,207,p<<11,t,0,0,1);
            if(dst!=current138() || (s[84]>>3)!=p)return 1;
        }
        mask&=~(1u<<p);
        s[86]=0;s[87]=0x42;s[88]=0x21;s[89]=mask;s[91]=mask>>8;
        s[90]=(s[89]+17*s[91]+53)&127;
        if(mask)s[86]=0x47;
        destination138=0;
    }else if(key==12)destination138=0;
    else if(key>=11&&key<=15)return 1;
    else{destination138=0;smp_overlay_dirty=1;return 0;}
    smp_overlay_dirty=1;return 1;
}
