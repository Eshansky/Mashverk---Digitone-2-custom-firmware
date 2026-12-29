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
/* Indexed by the four-bit step nibble. Lower eight values all represent off.
   For depth 127, attenuation[0] maps to silence after rounding and saturation. */
static const unsigned attenuation102[16]={
    264213,264213,264213,264213,264213,264213,264213,264213,
    231186,198160,176142,132106,88071,66053,33027,0
};
static inline void pulse_tick(int i,const u16 *v,int trig,int fresh){
    Pulse *p=pulses+i;
    unsigned ph=p->phase,k=p->step;
    int gain=p->gain;
    if(fresh || !gain){gain=32769;ph=k=0;}
    if(trig && v[14])ph=k=0;
    unsigned n=(v[9]>>8)&31;
    if(n-1>=16)n=16;
    if(k>=n)k=0;
    unsigned raw=(v[16+(k>>2)]>>(4*(k&3)))&15;
    /* Common plateaus. A disabled step still has to track any live DEP edits. */
    if(!(raw&8))raw=0;
    if(!raw && gain==1 && (v[15]&0x7f00)==0x7f00)goto mute;
    if((raw&8) && ph>=(((v[12]>>8)&127)+1)*168750u){
        unsigned next=k+1;
        if(next>=n || !(v[16+(next>>2)]&(8u<<(4*(next&3)))))raw=0;
    }
    if(raw==15 && gain==32769)goto advance;
    int target=32769;
    if(raw!=15){
        target-=((attenuation102[raw]*((v[15]>>8)&127)+512)>>10);
        if(target<1)target=1;
    }
    if(gain<target){
        gain+=slew69[(v[10]>>8)&127];
        if(gain>target)gain=target;
    }else if(gain>target){
        gain-=slew69[(v[11]>>8)&127];
        if(gain<target)gain=target;
    }
    if(gain!=32769){
mute:   ;
        u16 *vol=(u16 *)(FRAME+146*i+168+2*90);
        *vol=(((u32)*vol*(gain-1))+16384)>>15;
    }
advance: ;
    unsigned bpm=((volatile u16 *)FRAME)[108];
    if(bpm-1200u>46800u)bpm=14400;
    ph+=bpm*pulse_rates[(v[8]>>8)&7];
    if(ph>=21600000u){ph-=21600000u;k++;}
    p->phase=ph;p->step=k;p->gain=gain;
}

static inline void pulse144(Pulse *p,const u16 *v,int fresh,u16 *vol){
    unsigned ph=p->phase,k=p->step;
    int gain=p->gain;
    if(fresh || !gain){gain=32769;ph=k=0;}
    
    unsigned n=(v[9]>>8)&31;
    if(n-1>=16)n=16;
    if(k>=n)k=0;
    unsigned raw=(v[16+(k>>2)]>>(4*(k&3)))&15;
    /* Common plateaus. A disabled step still has to track any live DEP edits. */
    if(!(raw&8))raw=0;
    if(!raw && gain==1 && (v[15]&0x7f00)==0x7f00)goto mute;
    if((raw&8) && ph>=(((v[12]>>8)&127)+1)*168750u){
        unsigned next=k+1;
        if(next>=n || !(v[16+(next>>2)]&(8u<<(4*(next&3)))))raw=0;
    }
    if(raw==15 && gain==32769)goto advance;
    int target=32769;
    if(raw!=15){
        target-=((attenuation102[raw]*((v[15]>>8)&127)+512)>>10);
        if(target<1)target=1;
    }
    if(gain<target){
        gain+=slew69[(v[10]>>8)&127];
        if(gain>target)gain=target;
    }else if(gain>target){
        gain-=slew69[(v[11]>>8)&127];
        if(gain<target)gain=target;
    }
    if(gain!=32769){
mute:   ;

        *vol=(((u32)*vol*(gain-1))+16384)>>15;
    }
advance: ;
    unsigned bpm=((volatile u16 *)FRAME)[108];
    if(bpm-1200u>46800u)bpm=14400;
    ph+=bpm*pulse_rates[(v[8]>>8)&7];
    if(ph>=21600000u){ph-=21600000u;k++;}
    p->phase=ph;p->step=k;p->gain=gain;
}
