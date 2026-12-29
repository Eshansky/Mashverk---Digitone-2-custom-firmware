/* TWIN / CYCLE boot working set. Only the UI poller updates the queue.
 * The ISR sees two fixed masks, never sequencer RAM. */
typedef struct {
    u32 seen[6], track[6], base[6];
    u32 next_sample, staged, side, skip_early, read_twin, invalid, fail;
    unsigned short tail[2][32];
} boot132;
static boot132 q132 __attribute__((section(".slots129")));

enum { TRACKS133=16, PAT_TRACK133=1701, PAT_LOCK133=97872, PAT_LEN133=122196,
       PAT_MODE133=122201, TR_LEN133=1164, LANES133=80, LANE_SIZE133=258,
       INDEX133=LANES133*LANE_SIZE133, PARAMS133=101 };
_Static_assert(INDEX133==20640 && INDEX133+TRACKS133*PARAMS133==22256,"OS 1.11 lock layout");
static inline void add133(u32 *m,u32 type,u32 v){
    if(v>=128)return; /* includes 0xffff, the empty step */
    u32 k=type==15?(v<64?63-v:v-64):64+v;
    m[k>>5]|=1u<<(k&31);
}
static inline u32 length133(const volatile u8 *p){
    return ((u32)p[0]<<8)|p[1];
}
/* Use the OS index (0x4003cdba) and the track layout used by sl_nxt.
 * Track records have odd stride. Keep every RAM fetch byte aligned. */
static void selection133(u32 *base,u32 *all){
    u32 kit=*(volatile u32 *)0x800052a0u;
    u32 pat=*(volatile u32 *)0x42c5a9a0u;
    for(u32 i=0;i<6;i++)base[i]=all[i]=0;
    if(kit<0x40000400u || kit>0x46800000u-52u-16u*1163u)return;
    const volatile u8 *p=(const volatile u8 *)pat;
    int live=pat>=0x40000400u && pat<=0x46800000u-PAT_MODE133-1u;
    const volatile u8 *pool=live?p+PAT_LOCK133:0;
    for(u32 t=0;t<TRACKS133;t++){
        volatile const u8 *s=(const volatile u8 *)(kit+52u+1163u*t);
        u32 type=s[222];
        if(type!=15 && type!=18)continue;
        const volatile u8 *track=live?p+PAT_TRACK133*t:0;
        u32 count=live?length133(p[PAT_MODE133]?track+TR_LEN133:p+PAT_LEN133):0;
        for(u32 j=0;j<2;j++){
            u32 at=j?(type==15?41:52):35;
            add133(base,type,s[20+2*at]);
            if(!count || count>128)continue;
            u32 ix=pool[INDEX133+PARAMS133*t+at];
            if(ix>=LANES133)continue;
            const volatile u8 *r=pool+LANE_SIZE133*ix;
            if(r[0]!=at || r[1]!=t)continue;
            for(u32 step=0;step<count;step++){
                u32 v=r[2+2*step];
                if(v<128 && (track[2*step+1]&1))add133(all,type,v);
            }
        }
    }
    /* A pointer switch during a scan invalidates the old step data. */
    int changed=pat!=*(volatile u32 *)0x42c5a9a0u;
    for(u32 i=0;i<6;i++)all[i]=base[i]|(changed?0:all[i]);
}
static void select132(void){
    u32 base[6],all[6];selection133(base,all);
    for(u32 i=0;i<6;i++){q132.track[i]=all[i];q132.base[i]=base[i];}
}
enum { ANY133, HOT133, BASE133 };
static u32 pick132(u32 first,u32 stop,int tier){
    for(u32 i=first;i<stop;i++){
        u32 available=~q132.seen[i];
        if(tier)available&=tier==BASE133?q132.base[i]:q132.track[i];
        if(available){
            u32 ix=i*32;
            while(!(available&1u)){ix++;available>>=1;}
            return ix-first*32;
        }
    }
    return 128;
}
static void seen132(u32 k){q132.seen[k>>5]|=1u<<(k&31);}
static int defer_twin132(int tier);
