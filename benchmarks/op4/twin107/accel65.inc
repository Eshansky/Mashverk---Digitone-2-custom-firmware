/* SYN page calls OS 1.11 knob_step with the actual timer, remainder,
   direction and rest state. Keep its result for the matching setter.
   The original record 252 supplies the ordinary 7-bit knob descriptor. */
extern u32 op_event;
static u32 native_seq __attribute__((section(".data")))=0;
static int native_id __attribute__((section(".data")))=0;
static int native_delta __attribute__((section(".data")))=0;

/* IDs of DRIF, RSET and TUNE. 263 keeps the TUN1 profile while 238 is remapped. */
enum { DIAL=252, CHOICE=249, TUNING=263 };
static int native_profile(int t,int id,u8 *s){
    int n=t==6?48:t==7?22:t==8||t==10?32:t==9?40:16;
    const unsigned short *ids=t==6?opids:t==7?wids:t==8?chids:t==9?czids:t==10?scids:drids;
    for(int j=0;j<n;j++)if(ids[j]==id){
        if(t==15)return j==0||j==4?TUNING:j==7?CHOICE:DIAL;
        if(t==6)return (j<40?optop[j]==127:j>=44)?DIAL:CHOICE;
        if(t==7)return j==8||j==15?TUNING:j==16?CHOICE:DIAL;
        if(t==8)return chtop[j]<127||(j>=24&&j<28&&!chdecode(28,s[SOUND_VALUES+2*chslots[28]]))?CHOICE:DIAL;
        if(t==9)return cztop[j]<=32?CHOICE:DIAL;
        if(!j)return TUNING;
        if(t==10)return sctop[j]==127?DIAL:CHOICE;
        return j==(t==14?8:1)?CHOICE:DIAL;
    }
    return 0;
}
int step65(int id,u32 caller,u32 state,int knob,int delta,u32 descriptor,int fine){
    (void)caller;
    int use=0;
    native_id=0;
    if(!smp_func_held&&!fine&&id>=205&&id<=262){
        u8 *kit=*(u8 *volatile *)0x800052a0u;
        int track=*(volatile u8 *)0x42431a6cu;
        if(kit&&track<16){
            u8 *s=kit+52+1163u*track;
            int t=s[SOUND_TYPE];
            if(t>=5&&t<=15)use=native_profile(t,id,s);
        }
    }
    if(use)descriptor=*(volatile u32 *)(0x4243325cu+68u*use+16);
    int change=((int (*)(u32,int,int,u32,int))0x4011336eu)(state,knob,delta,descriptor,fine);
    if(use&&change){
        native_seq=op_event;
        native_id=id;
        native_delta=use==TUNING?change:change>>8;
    }
    return change;
}
static inline int native_turn(int id){
    return native_id==id && native_seq==op_event && !smp_func_held ? native_delta:0;
}
