/* Q: 2,700,000 units per sixteenth at 1500 frames/s and BPM x120.
   The 1.11 sequencer saves the current master step at +0x20 before
   incrementing its next step. Follow this stamp, independent of track 1. */
#define STEPLEN89 2700000u
static u32 phase89,step89,prev89,mode89;
static u32 phase_at89(u32 bpm){
    if(*(volatile u32 *)0x42c5a918u==1){
        static const u8 ticks[]={3,4,6,8,12,24,48};
        u32 scale=*(volatile u8 *)0x42c5a9d8u;
        u32 n=ticks[scale<7?scale:2];
        u32 tick=*(volatile u8 *)0x42c5a91eu;
        step89=*(volatile u16 *)0x42c5a920u&15;
        if(tick>=n)tick=0;
        u32 stamp=1+tick+(step89<<6)+(n<<10);
        if(stamp!=prev89){
            prev89=stamp;
            phase89=(STEPLEN89/n)*tick;
        }
        /* Interpolate between sequencer ticks. Each tick is 1/24 quarter. */
        if(phase89<STEPLEN89)phase89+=bpm*6/n;
        return phase89;
    }
    prev89=0;
    phase89+=bpm;
    if(phase89>=STEPLEN89){phase89-=STEPLEN89;step89=(step89+1)&15;}
    return phase89;
}
/* Bit masks grow at 16-unit milestones. A new group fades in by
   extending the window from the beginning of each selected step. */
static inline u32 hit89(int depth,u32 rank,u32 phase){
    int q=depth-16*(int)rank;
    if(q<=0)return 0;
    return q>=16 || (rank==7 && depth==127) || phase<(u32)q*168750u;
}
/* Control datagram split around Ping Pong. 6 = low byte, 7 = high byte
   and DROP/record/repeat. Only the complete pair latches on the DSP. */
static u32 grid89(u32 drop,u32 frez,u32 time){
    static const u8 ranks[]={8,3,5,2,6,3,4,1,7,3,5,2,6,3,4,0};
    static const u8 franks[]={8,3,2,5,6,3,1,4,7,3,2,5,6,3,0,4};
    static const u8 rates[]={2,3,4,6,8,12,16,24,32,64};
    static u32 pending,prevtime,divisor,span;
    u32 bpm=((volatile u16 *)FRAME)[108];
    if(bpm<1200 || bpm>48000)bpm=14400;
    u32 phase=phase_at89(bpm);
    if(!drop&&!frez){mode89=0;return 0;}
    /* Two of four slots carry the gesture. The other two retain the
       complete HW88 transport including every FILT group and DIFF. */
    u32 slot=mode89++&3;
    if(slot&1)return 0;
    if(slot==2)return pending;
    u32 k=step89;
    u32 cut=hit89(drop,ranks[k],phase);
    u32 repeat=hit89(frez,franks[k],phase);
    if(time>=10)time=(k&3)<2?2:(k&3)==2?4:6;
    if(prevtime!=time || divisor!=bpm){
        prevtime=time;divisor=bpm;
        u32 d=bpm*rates[time];
        span=(691200000u+d/2)/d;
        if(span>65472)span=65472;
    }
    pending=0x7000u|(span>>8)|(cut<<9)|((frez!=0)<<10)|(repeat<<11);
    return 0x6000u|(span&255);
}
