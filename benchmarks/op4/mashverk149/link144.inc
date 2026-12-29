/* One complete list, single producer. TDM slot 8 is committed last.
   The sampler remains sole owner of its normal sequence and ACK. */
static inline unsigned send144(volatile u32 *t,unsigned busy){
    volatile u32 *ctrl=(volatile u32 *)0x4689f200u;
    unsigned stamp=ctrl[0],len=ctrl[1],tick=ctrl[100];
    if(!len&&!tick)return 0;
    if(!len){if(tick>8)tick=8;ctrl[100]=tick-1;}
    else ctrl[100]=16;
    if(stamp&1||len>4)return 0;
    unsigned n=ctrl[101]+1;ctrl[101]=n;
    if((busy && (n&3))||(!busy&&len&&(n&1)))return 0;
    unsigned size=24*len;
    u32 s=0x1771+len,w=s;
    unit(t,1,len);
    for(unsigned i=0;i<size;i++){
        unsigned a=ctrl[2+i]&65535;
        unit(t,i+2,a);s+=a;w+=s;
    }
    if(ctrl[0]!=stamp)return 0;
    unit(t,2+size,s);
    unit(t,3+size,w);
    unit(t,0,0x4b44);
    return 1;
}
