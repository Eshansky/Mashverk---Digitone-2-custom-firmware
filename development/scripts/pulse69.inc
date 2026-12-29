#include "pulse70.h"
u32 pulse_cursor;
extern u32 lfo4_get_sound;
const u32 fx_pages[2]={16,38};
static const struct {u32 len,cap,refs;char text[11];} title69={10,10,0xffffffff,"Pulse Gate"};
/* The two layouts use the same persistent parameter ids. A zero id disables
   an encoder in the native turn, push and parameter-lock paths. */
const u32 pulse_record[11]={(u32)title69.text,(u32)title69.text,335,337,336,340,339,0,0,333,10};
const u32 pulse_edit_record[11]={(u32)title69.text,(u32)title69.text,335,337,336,340,338,0,0,334,10};
typedef struct {u32 phase;int step,gain;} Pulse;
static Pulse pulses[16];
/* 48 kHz / 32. BPM x120, with two phase units per quarter-note step. */
static const u8 pulse_rates[8]={1,2,3,4,6,8,12,16};
static inline void pulse_tick(int i,const u16 *v,int trig,int fresh){
    Pulse *p=pulses+i;
    u16 *vol=(u16 *)(FRAME+146*i+168+2*90);
    if(fresh || p->gain==0){p->gain=32769;p->phase=p->step=0;}
    if(trig && v[14]){p->phase=0;p->step=0;}
    int n=(v[9]>>8)&31;
    if(n<1||n>16)n=16;
    if(p->step>=n)p->step=0;
    int k=p->step;
    /* Adjacent enabled steps sustain, with a timed release on the last.
       At the cycle boundary a run that fills LEN still has a gate end. */
    static const int attenuation[]={264213,231186,198160,176142,132106,88071,66053,33027,0};
    int raw=(v[16+(k>>2)]>>(4*(k&3)))&15;
    int level=(raw&8)?1+(raw&7):0;
    u32 gate=((v[12]>>8)&127)+1;
    if(level && p->phase>=gate*168750u){
        int next=k+1;
        if(next>=n || !(v[16+(next>>2)]&(8u<<(4*(next&3)))))level=0;
    }
    int target=32769-((attenuation[level]*((v[15]>>8)&127)+512)>>10);
    if(target<1)target=1;
    int change=target-p->gain;
    if(change){
        int speed=slew69[(v[change>0?10:11]>>8)&127];
        if(change>speed)change=speed;
        if(change< -speed)change= -speed;
        p->gain+=change;
    }
    if(p->gain!=32769)*vol=(((u32)*vol*(p->gain-1))+16384)>>15;
    u32 bpm=((volatile u16 *)FRAME)[108];
    if(bpm<1200 || bpm>48000)bpm=14400;
    p->phase+=bpm*pulse_rates[(v[8]>>8)&7];
    if(p->phase>=21600000u){p->phase-=21600000u;p->step++;}
}

