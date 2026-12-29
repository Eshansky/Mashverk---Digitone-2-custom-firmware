/* A turn that lands on one of LFO4's slots.
 *
 * The firmware writes a parameter value at 0x40037be8 as `values[d2] = d3`,
 * reached only when `d2 <= 100`. `csrc/lfo4/hooks.S`'s `lfo4_set_stub` takes
 * over that bound: slots the firmware owns go on to its own write untouched,
 * and 101..108 come here instead with the live sound the firmware's own
 * virtual call produced -- the same pointer, not one this code went looking
 * for.
 *
 * One subject: turning a parameter id into a table write. It does not know how
 * the sound was found, what a page is, or how a value is displayed.
 */
#include "slots.h"
#include "pulse70.h"

/* What happened, for the harness: a count says a turn arrived, the slot says
 * which parameter, and `lfo4_set_sound` says which sound took it. A probe that
 * only counts cannot tell a write to the right slot from a write to slot 1. */
u32 lfo4_sets, lfo4_sets_ignored;
u32 lfo4_set_sound, lfo4_set_slot, lfo4_set_value;

/* **An LFO4 edit announces itself the way a stock sound change does.**
 *
 * Measured on the instrument 2026-09-25 (two read-only `#MRAM_DUMP`s): an
 * unsaved stock edit is in the working-state image after a power-cycle, at its
 * stored record, and an unsaved LFO4 edit is not. The stock writer is
 * `Sound::updateMirror`; it is told about a change by an event through the
 * sound's holder. A stock knob sends `SoundParamChangedInfo` with its slot --
 * no good for LFO4, whose slots 101..108 the writer and the engine would both
 * index out of range. So LFO4 sends what a stock *whole-sound* change sends,
 * `SoundConfigChangedInfo`, byte for byte as the sender at `0x4004b25a` does.
 * The writer then re-serialises this sound into its stored record through
 * `SAVE`, and `lfo4_on_save` puts LFO4's lane in with everything else. The
 * firmware does the writing and the addressing; LFO4 only supplies its values
 * (owner, 2026-09-25: *"provide our values to it so it persists them together
 * with the factory values"*).
 *
 * **Once per pending job, not once per knob step.** The re-serialise is a
 * queued job and the queue does not collapse repeats; it reads the table when it
 * runs, so one queued job carries every edit made before it runs. `lfo4_on_save`
 * clears the mark when that job saves this sound. A mark older than roughly
 * four seconds of ticks is treated as lost, so an announcement is never
 * suppressed for good. */
struct lfo4_info { u32 vtable; u8 flag; u8 pad[3]; };
typedef void (*notify_fn)(u32 holder, struct lfo4_info *info);

u32 lfo4_announced, lfo4_announce_held;
u32 lfo4_pending_sound;
static u32 pending_at;
extern u32 lfo4_refreshes;

static void announce(u32 sound, u32 holder)
{
    struct lfo4_info info;
    u32 vt;

    if (!holder)
        return;
    if (lfo4_pending_sound == sound && lfo4_refreshes - pending_at < 100000u) {
        lfo4_announce_held++;
        return;
    }
    vt = *(volatile u32 *)holder;
    if (!vt)
        return;
    info.vtable = DN2_SOUND_CONFIG_CHANGED;
    info.flag = 1;
    info.pad[0] = info.pad[1] = info.pad[2] = 0;
    lfo4_pending_sound = sound;
    pending_at = lfo4_refreshes;
    lfo4_announced++;
    ((notify_fn)(*(volatile u32 *)(vt + DN2_HOLDER_NOTIFY)))(holder, &info);
}

void lfo4_on_set(u32 sound, u32 slot, u32 value, u32 holder)
{
    if (slot < LFO4_SLOT0 || slot >= LFO4_SLOTN || !sound) {
        lfo4_sets_ignored++;
        return;
    }
    lfo4_sets++;
    lfo4_set_sound = sound;
    lfo4_set_slot = slot;
    lfo4_set_value = value & 0xFFFF;
    if(slot==107){
        unsigned n=value>>8;
        ext_set(sound,6,0x2300|(n<=16?n:16));announce(sound,holder);return;
    }
    if(slot>=109){
        u16 cfg=ext_get(sound,13);
        if(slot>=120){
            unsigned m=machine100(cfg),j=slot-120,k=lane100(j);
            if(m<2||m==5)return;
            int n=((short)value)>>8;
            if(n<0)n=0;
            unsigned top=limit100(m,j);
            if((unsigned)n>top)n=top;
            ext_set(sound,k,(ext_get(sound,k)&0xff00)|n);
            announce(sound,holder);
            return;
        }
        if(slot>=117){
            if(!(cfg&0x8000))return;
            int n=((short)value)>>8;
            if(slot==117){n+=63;if(n<0)n=0;if(n>126)n=126;cfg=(cfg&0xff80)|n;}
            if(slot==118)cfg=(cfg&0xff7f)|(n>0?128:0);
            if(slot==119)cfg=(cfg&0x80ff)|((n>0?n:0)<<8);
            ext_set(sound,13,cfg);
            announce(sound,holder);
            return;
        }
        if(cfg)return;
    }
    if(slot==110 && pulse_cursor>=(value>>8))pulse_cursor=(value>>8)?(value>>8)-1:0;
    if(slot==114)pulse_set(sound,value);
    else ext_set(sound,slot-LFO4_SLOT0,(u16)value);
    announce(sound, holder);
}

/* Only rotate LEN active nibbles. A muted step still carries its level.
   Prepare all four words before writing and notify the mirror once. */
void pulse_rotate(u32 sound,u32 holder,int right){
    u32 len=pulse_len(sound);
    if(len<2)return;
    u16 old[4],next[4];
    for(u32 j=0;j<4;j++)old[j]=next[j]=ext_get(sound,16+j);
    for(u32 i=0;i<len;i++){
        u32 from=right?(i?i-1:len-1):(i+1==len?0:i+1);
        u32 value=(old[from>>2]>>((from&3)*4))&15;
        u32 shift=(i&3)*4;
        next[i>>2]=(next[i>>2]&~(15u<<shift))|(value<<shift);
    }
    int changed=0;
    for(u32 j=0;j<4;j++)if(old[j]!=next[j]){
        ext_set(sound,16+j,next[j]);
        changed=1;
    }
    if(changed)announce(sound,holder);
}
void pulse_enable(u32 sound,u32 holder,u32 on){
    u32 k=pulse_index(sound);
    if(pulse_change(sound,k,(pulse_step(sound,k)&7)|(on?8:0)))announce(sound,holder);
}
static const u8 init100[6][9]={{22,16,32,54,23,5,64,96},{88,45,64,32,1,1,80,76},{43,56,127,127,73,65,85,127},{62,64,54,105,0,64,45,76},{88,73,39,93,1,52,22,48},{79,64,80,64,0,64,14,127}};
void select97(u32 sound,u32 holder,u32 which){
    if(!sound||which>8)return;
    const u8 *initial=init100[which>=6?which-3:which>=2&&which<=4?which-2:0];
    u32 was=machine100(ext_get(sound,13));
    if(was==which)return;
    /* A confirmed insert change must not reinterpret an old target. */
    for(unsigned j=0;j<3;j++){
        u8 *dest=(u8 *)sound+28+16*j;
        if(*dest>=109 && *dest<=127){dest[0]=0;dest[1]=0;}
    }
    if((ext_get(sound,3)>>8)>=109)ext_set(sound,3,0);
    if(which==5){
        ext_set(sound,13,0x2000);
        for(unsigned j=8;j<20;j++)if(j!=13)ext_set(sound,j,ext_default[j]);
        announce(sound,holder);return;
    }
    /* Clear the active tag before repurposing low bytes. */
    if((was>=2&&was!=5) || which>=2){
        ext_set(sound,13,0x2000);
        for(u32 j=0;j<7;j++){
            unsigned k=lane100(j);
            ext_set(sound,k,(ext_get(sound,k)&0xff00)|(which>=2?initial[j]:0));
        }
    }
    ext_set(sound,13,which>=2?tag100(which)|initial[7]:which?0xb053:0);
    announce(sound,holder);
}
