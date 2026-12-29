/* The sample machines' controls as the DT2 handles them (v0.15, docs/sampler.md):
 *
 *   smp_quant   one detent a choice. A control with a few choices (PLAY, MODE, BARS,
 *               SEG, GRID, SLCE, the recorder's SRC) sits on a record of 0..127 or so;
 *               the stock setter (0x40037b74) now asks smp_quant before it writes the
 *               value, and a small turn moves to the next choice instead of the next
 *               value. Only for a sound whose machine is one of ours, only these slots.
 *   smp_formats the value the header shows when a control moves: the choice's name
 *               (FWD, 1/4, 1/16, a sample's name, IN, TRK3, MONO L, ON ...) instead of
 *               WaveTone's (Prim., Harm., a number). The records' formatters are swapped
 *               while a sample machine's track is the active one, as wr_names swaps their
 *               names, and put back otherwise.
 */
#include "wr_gen.h"
static const unsigned short spids[18]={207,212,245,252,253,254,255,256,257,258,260,261,262,227,228,229,238,237};
static const unsigned short cyids[24]={207,256,245,212,257,258,260,261,262,227,228,229,230,231,232,248,233,253,236,247,252,255,234,208};

typedef unsigned int u32;
typedef unsigned short u16;
typedef unsigned char u8;

#define SEG_DETENTS 3                           /* v0.25: WERP's SEG, detents a choice */
#define CHOICE_DETENTS 4                        /* v0.26: PLAY, MODE, BARS, GRID */
#define PLAY_DETENTS 2                          /* v0.53 (owner: PLAY's four took too much turning, above all
                                                 * locking a trig): FWD .. RLOOP in 6 detents, not 12 */
#define SOUND_TYPE 0xDE                         /* the sound's machine type byte */
#define SOUND_VALUES 0x14                       /* its values, a 16-bit word a slot */
#define MNM_TUNE_J 7                            /* TUNE: knob H on every Monomachine machine */
#define MNM_TUNE_REC 240u                       /* its record (perc_param_ids[7]) */
#define RECORD_FMT(id) (*(void **)(0x468FFFCCu + 60u * (id) + 0x34u))
#define RECORD_LO(id) (((const int *)(0x468FFFCCu + 60u * (id)))[2] >> 8)

extern int smp_count(void);
extern const char *smp_name(int k);

static int zone_of(const struct smp_q *q, int c)
{
    int z = 0;
    while (z < q->n - 1 && c >= q->th[z])
        z++;
    return z;
}

/* v0.27: the Monomachine machines' choices (waves, switches, consonants, PCH's steps) as the
 * sample machines' (owner: "remember the detents ... on the ones with choices"): a short list
 * (8 or fewer) four detents a choice, a long one (the 32/64 waves, the 21 consonants, PCH's 33
 * steps) one detent a choice; a knob as it is. The choice is the page's (page.c mnm_text):
 * knob = the value over its record's span x 127, rounded; choice = knob x n / 128, or PCH's
 * table. A choice is written as the middle of its knob range. */
static int mnm_kn(int j, int v)
{
    int top = mnm_top[j];
    v -= mnm_lo[j];
    v = v < 0 ? 0 : v > top ? top : v;
    return (v * 254 + top) / (2 * top);
}

static int mnm_ch(int n, int k)
{
    return mnm_choice(n, k);                    /* v0.60: wr_gen.h's (PCH, FM+'s listed) */
}

static int mnm_rep(int j, int n, int c)        /* the value (coarse) in the middle of choice C */
{
    int a = -1, b = -1;
    for (int k = 0; k < 128; k++)
        if (mnm_ch(n, k) == c) {
            if (a < 0)
                a = k;
            b = k;
        }
    if (a < 0)
        a = b = 0;
    int k = (a + b) / 2, top = mnm_top[j];
    return mnm_lo[j] + (k * 2 * top + 127) / 254;
}

/* v0.47: the Monomachine's TUNE (owner: FUNC + turn did not snap; the header said 0%..100%).
 * TUNE is the Monomachine's knob 0..127, 64 in tune, 32 a semitone (dnfw.mnm.machines: F =
 * note x 2048 / 12 + TUNE x 683 / 128): -2..+2 semitones. Its record spans 0..100, and the
 * knob is that x 127 / 100, rounded (page.c mnm_knob, the DSP's), so not every knob is there:
 * a value is written as the record value whose knob is nearest (perc.live.knob_word). FUNC +
 * turn moves to the next semitone the knob's way: 0, 32, 64, 96, 127. */
static int mnm_val_for(int j, int k, int t, int dir)
{
    /* the record's coarse value whose knob is past K the knob's way and nearest T (a tie: the
     * one further that way), so a click always moves */
    int top = mnm_top[j], best = -1, bd = 1000;
    for (int v = 0; v <= top; v++) {
        int kv = (v * 254 + top) / (2 * top);
        if (dir > 0 ? kv <= k : kv >= k)
            continue;
        int d = kv - t;
        if (d < 0) d = -d;
        if (d < bd || (d == bd && dir > 0)) { bd = d; best = v; }
    }
    return best < 0 ? -1 : mnm_lo[j] + best;
}

static int mnm_tune_step(int old, int dir)
{
    int k = mnm_kn(MNM_TUNE_J, old >> 8), t;
    if (dir > 0)
        t = k >= 127 ? 127 : (k / 32 + 1) * 32;
    else
        t = k <= 0 ? 0 : ((k - 1) / 32) * 32;
    if (t > 127) t = 127;
    int v = mnm_val_for(MNM_TUNE_J, k, t, dir);
    return v < 0 ? old : v << 8;                /* at the end already: as it is */
}

/* v0.66 (owner, 2026-11-20: "i would like it to jump when func is held"): FUNC + turn on FM+
 * DYN's continuous frequencies jumps to the next whole ratio the knob's way, as TUNE jumps a
 * semitone; a plain turn stays continuous (the Monomachine's: "set continuously"). The ratio
 * is the page's (mnm_cont_text): 1FRQ (LIN2) 2 k / 128, 2FRQ (SQR4) 4 (k / 128)^2, so the
 * whole ratios sit at knob 0, 64, 127 (LIN2) and 0, 64, 91, 111, 127 (SQR4: 2.02 and 3.00,
 * the nearest the knob's 128 steps reach). */
static const unsigned char frq_lin2[] = {0, 64, 127};
static const unsigned char frq_sqr4[] = {0, 64, 91, 111, 127};
int mnm_frq_target(int n, int k, int dir)       /* the whole ratio's knob past K, or K */
{
    const unsigned char *w = n == MNM_LIN2 ? frq_lin2 : frq_sqr4;
    int c = n == MNM_LIN2 ? (int)sizeof frq_lin2 : (int)sizeof frq_sqr4;
    if (dir > 0) {
        for (int i = 0; i < c; i++)
            if (w[i] > k)
                return w[i];
    } else
        for (int i = c - 1; i >= 0; i--)
            if (w[i] < k)
                return w[i];
    return k;
}

static int mnm_frq_step(int j, int n, int old, int dir)
{
    int k = mnm_kn(j, old >> 8), t = mnm_frq_target(n, k, dir);
    if (t == k)
        return old;                             /* at the end already: as it is */
    int v = mnm_val_for(j, k, t, dir);
    return v < 0 ? old : v << 8;
}

static int fq_click __attribute__((section(".data.op0"))) = 0;      /* v0.32: a FUNC click (+1/-1), else 0 */

static int mnm_quant(int mi, int slot, int old, int value)
{
    int j = 0;
    while (j < 8 && mnm_slot[j] != slot)
        j++;
    if (j == 8 || !mnm_choices[mi][j] || mnm_cont(mnm_choices[mi][j]))
        return value;                           /* not one of the eight, or a knob (v0.60: DYN's FRQs too) */
    int n = mnm_choices[mi][j], count = mnm_count(n);
    int oc = old >> 8, nc = (value >> 8) & 0xFF, d = nc - oc;
    if (nc == oc)
        return value;
    int c;
    if (d >= -8 && d <= 8) {
        static int m_acc __attribute__((section(".data.op1"))) = 0;
        static u32 m_at __attribute__((section(".data.op2"))) = 0;
        static int m_slot __attribute__((section(".data.op3"))) = -1;
        int need = fq_click ? 1 : count <= 8 ? 4 : 1;   /* v0.32: FUNC: one a click */
        u32 now = *(volatile u32 *)0x4058E8D4u;
        int dir = d > 0 ? 1 : -1;
        if (now - m_at > 3000u || (m_acc > 0) != (dir > 0) || m_slot != slot)   /* 2 s */
            m_acc = 0;
        m_at = now;
        m_slot = slot;
        m_acc += dir;
        if (m_acc > -need && m_acc < need)
            return old;                         /* not yet: the choice stays */
        m_acc = 0;
        c = mnm_ch(n, mnm_kn(j, oc)) + dir;
    } else {
        c = mnm_ch(n, mnm_kn(j, nc));          /* a jump: the choice it lands in */
    }
    if (c < 0) c = 0;
    if (c > count - 1) c = count - 1;
    return mnm_rep(j, n, c) << 8;
}

/* v0.32: FUNC + turn on our machines' controls (a tester's list, v0.30; the owner: a
 * control that jumps with FUNC should go on jumping to its next value, one that does not
 * should not move). Stock gives some parameter records a FUNC jump (WaveTone's TUNE by
 * octaves, its waves). Our controls sit on stock records, and on most of the ones that
 * carry a jump the stock jump lands on one fixed value and stays there (TUNE at 50, BR1 SU
 * at 0, PLAY MODE at 0 ...). So, with FUNC held, a fresh knob turn and a track on one of
 * our machines, each control is one of:
 *   KEEP    stock's jump is right for it: the sample machines' TUNE and PERC's first
 *           control (record 238: by octaves), PERC's TYPE;
 *   CHOICE  a control of choices (waves, modes, voice types, SEG, BARS, PCH): the next
 *           choice the way the knob turned, one a click;
 *   NONE    anything else: it does not move, as a stock control with no jump.
 * The knob comes from the UI item (rec.c smp_ui_pop: smp_knob_d, smp_knob_at). */
extern int smp_func_held;
extern int smp_knob_d;
extern u32 smp_knob_at;
#define KNOB_FRESH 150u                         /* 100 ms: the turn this write comes from */
enum { F_OFF, F_KEEP, F_CHOICE, F_NONE, F_TUNE, F_FRQ };
#define OWN_REC_FIRST 238u                      /* our records (dnfw.perc / dnfw.sampler machines) */
#define OWN_REC_LAST 260u

static int func_kind(u8 *s, int slot, u32 id)
{
    if (!smp_func_held || !smp_knob_d || *(volatile u32 *)0x4058E8D4u - smp_knob_at > KNOB_FRESH)
        return F_OFF;
    int ty = (signed char)s[SOUND_TYPE];
    /* v0.33: only our machines' own controls, records 238..260 (PERC's, the Monomachine's
     * and the sample machines' pages); LFO, filter, amp and FX keep stock's FUNC jumps (the
     * owner and a tester: LFO DEPTH and SPEED snapped to nothing on our tracks in v0.32) */
    if (id < OWN_REC_FIRST || id > OWN_REC_LAST)
        return F_OFF;
    if (ty == 5)                                /* PERC */
        return slot == PERC_PTCH_SLOT || slot == PERC_TYPE_SLOT ? F_KEEP : F_NONE;
    return F_OFF;
}

/* from the setter's write (hooks.S, smp_quant_hook): S = the sound, SLOT, VALUE the
 * value about to be written (coarse << 8 | fine), ID its record -> the value to write */
int smp_samp_direct __attribute__((section(".data.op4"))) = 0;   /* v0.55: smp_set_samp's own write */
/* Only invoked after matching a fresh panel event to the current track.
   Search strictly in the direction of travel. Never add a coarse delta
   to an off-grid value. Keep ordinary encoder ranges outside the grid. */
static int snap_oct(int x,int center,int unit,int count,int dir){
    int n=-count*dir;
    for(;;n+=dir){
        int q=center+n*unit;
        if((q-x)*dir>0)return q;
        if(n==count*dir)return x;
    }
}
/* Encoded wavetable selectors can be off-grid after randomization or
   a CHIP macro destination change. Compare the stored byte before decoding. */
static int snap_wave(int x,int last,int dir){
    for(int k=dir>0?0:last;k>=0 && k<=last;k+=dir){
        int q=(k*127+last/2)/last;
        if((q-x)*dir>0)return q;
    }
    return dir>0?127:0;
}
/* Encoded as (x+1)/4. Integral ratios have both low bits set.
   Sub-unity ratios remain accessible with the normal encoder. */
static int snap_ratio(int x,int dir){
    if(dir>0)return x==127?127:(x+1)|3;
    return x<=3?x:((x-4)|3);
}
static int snap_dial(int x,int dir){
    if(dir>0)return x>=96?127:(x/32+1)*32;
    return x?(x-1)/32*32:0;
}
static int snap_signed(int x,int dir){
    return dir>0?(x<1?1:x<64?64:127):(x>64?64:x>1?1:x);
}
static int snap_level(int dir){return dir>0?100:0;}
/* WEST, drums and EP. A negative result delegates to the original
   machine-specific code, including its envelope acceleration. */
static int snap_sc(int t,int j,int x,int dir){
    if(t==10){
        if(j==8)return snap_ratio(x,dir);
        if(j==1||j==10)return snap_wave(x,3,dir);
        if(j==7||j==15)return snap_level(dir);
        if(j==2||j==4||j==9||j==23||j==26||j==31)return snap_signed(x,dir);
        if(j==3||j==5||j==6||(j>=12&&j<=14)||j==24||j==25||j==28)return snap_dial(x,dir);
        return -1;
    }
    if(t==14){
        if(j==1)return dir>0?127:0;
        if(j==7||j==11)return snap_level(dir);
        if(j==14)return snap_signed(x,dir);
        if(j==9||j==12)return snap_dial(x,dir);
        return -1;
    }
    if(j==15)return snap_level(dir);
    if(t==13){
        if(j==8)return snap_signed(x,dir);
        if(j==1||j==6)return -1;
    }else if(j<=4||j==9||(j==12&&t!=12))return -1;
    return snap_dial(x,dir);
}
/* SYN page calls OS 1.11 knob_step with the actual timer, remainder,
   direction and rest state. Keep its result for the matching setter.
   The original record 252 supplies the ordinary 7-bit knob descriptor. */
extern u32 op_event;
static u32 native_seq __attribute__((section(".data.op5")))=0;
static int native_id __attribute__((section(".data.op6")))=0;
static int native_delta __attribute__((section(".data.op7")))=0;

/* IDs of DRIF, RSET and TUNE. 263 keeps the TUN1 profile while 238 is remapped. */
enum { DIAL=252, CHOICE=249, TUNING=263 };
static int native_profile(int t,int id,u8 *s){
    if(t==19)return DIAL;
    int n=t==6?48:t==8||t==10?32:t==9?40:t>=20?8:t==18?24:t==17?18:16;
    const unsigned short *ids=t==6?opids:t==8?chids:t==9?czids:t==10?scids:t==18?cyids:t==17?spids:drids;
    for(int j=0;j<n;j++)if(ids[j]==id){
        if(t==20||t==21)return !j?TUNING:t==21&&j!=7?CHOICE:DIAL;
        if(t==18)return j==0||j==8||j==16?TUNING:j==3||j==11||j==7||j==15||j==18||j==19?CHOICE:DIAL;
        if(t==16||t==17)return j?DIAL:TUNING;
        if(t==15)return j==0||j==4?TUNING:j==7?CHOICE:DIAL;
        if(t==6)return (j<40?optop[j]==127:j>=44)?DIAL:CHOICE;
        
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
    if(caller==0x400675c4u&&smp_func_held&&delta&&knob>=0&&knob<8){
        int d=delta>0?1:-1;
        if((id>=353&&id<=376)||(id>=377&&id<=392)||(id>=402&&id<=409)||id==410||id==350||id==352||
           id==331||(id>=393&&id<=401)||(id==252||id==256)){
            int bus=0;
            if(id==252||id==256){
                u8 *kit=*(u8 *volatile *)0x800052a0u;
                int tr=*(volatile u8 *)0x42431a6cu;
                bus=kit&&tr<16&&kit[52+1163u*tr+SOUND_TYPE]==19;
            }
            if((id>300||bus)&&id!=389&&id!=365&&id!=366&&id!=383&&id!=404&&id!=405){
                u8 flag=0;int w=((int(*)(void*,u32,u8*))0x4006538eu)((void*)(state-148u),id,&flag);
                if(id==350){
                    int z=(short)w;
                    return (d>0?(z<0?0:16128):(z>0?0:-16128))-z;
                }
                if((unsigned)w<=32512u){
                    int x=w>>8;
                    int n=(id==359||id==378||id==382||id==394||id==410||(bus&&id==252))?snap_signed(x,d):snap_dial(x,d);
                    return (n<<8)-w;
                }
            }
        }
    }
    if(caller==0x400675c4u && id==328 && knob==5 && delta){
        u8 flag=0;
        int word=((int(*)(void *,u32,u8 *))0x4006538eu)((void *)(state-148u),id,&flag);
        if((unsigned)word>4096u)return 0;
        int n=(word>>8)+(delta>0?1:-1);
        return ((n<0?0:n>16?16:n)<<8)-word;
    }
    if(caller==0x400675c4u && delta && (id==257||id==230||id==261||id==248)){
        u8 *kit=*(u8 *volatile *)0x800052a0u;
        int track=*(volatile u8 *)0x42431a6cu;
        if(kit&&track<16){
            int t=kit[52+1163u*track+SOUND_TYPE];
            int speed=t==18&&knob==4&&(id==257||id==230);
            int anim=t==18&&knob==7&&(id==261||id==248);
            if(speed||anim){
                u8 flag=0;
                int (*get)(void *,u32,u8 *)=(void *)0x4006538eu;
                int word=get((void *)(state-148u),id,&flag);
                if((unsigned)word>32767u)return 0;
                int z=word>>8,d=delta>0?1:-1;
                if(anim){
                    int n=z+d;
                    return ((n<0?0:n>11?11:n)<<8)-word;
                }
                if(speed){
                    int mode=get((void *)(state-148u),id==257?261:248,&flag);
                    if(mode<1280){
                        if(smp_func_held)return ((d>0?(z>64?64:0):(z<64?64:127))<<8)-word;
                        u32 dial=*(volatile u32 *)(0x4243325cu+68u*DIAL+16);
                        return ((int (*)(u32,int,int,u32,int))0x4011336eu)(state,knob,-delta,dial,fine);
                    }
                    d=-d;
                }
                int h=(z>>3)+d;
                return (h<0?0:h>15?32512:((h*127+7)/15)<<8)-word;
            }
        }
    }

    /* SYN passes the encoder state at view+148. Use its displayed word,
       including any held trig. Compute one absolute target before the OS
       writes the delta. This is the only sample/direction quantizer. */
    if((id==drids[10]||id==drids[11])&&caller==0x400675c4u&&knob==(id==drids[10]?4:5)){
        u8 *kit=*(u8 *volatile *)0x800052a0u;
        int tr=*(volatile u8 *)0x42431a6cu;
        if(kit&&tr<16&&kit[52+1163u*tr+SOUND_TYPE]==15){
            u8 flag=0;
            int word=((int (*)(void *,u32,u8 *))0x4006538eu)((void *)(state-148u),id,&flag);
            if(!delta||(unsigned)word>32767u)return 0;
            int z=word>>8,mode=id==drids[10],k=mode?(z+32)>>6:z>>3;
            k+=delta>0?1:-1;
            if(k<0||k>(mode?2:15))return 0;
            int out=mode?(k==2?127:k*64):(k*127+7)/15;
            return (out<<8)-word;
        }
    }
    if((id==drids[1]||id==drids[5]) && caller==0x400675c4u){
        u8 *kit=*(u8 *volatile *)0x800052a0u;
        int track=*(volatile u8 *)0x42431a6cu;
        int enc=knob-(id==drids[1]?1:5);
        if(kit && track<16 && kit[52+1163u*track+SOUND_TYPE]==15 && (unsigned)enc<2){
            /* Remove the OS's x4 push gain as well as the speed curve. */
            if(fine)delta/=4;
            if(!delta)return 0;
            u8 flag=0;
            int word=((int (*)(void *,u32,u8 *))0x4006538eu)((void *)(state-148u),id,&flag);
            if((unsigned)word>32767u)return 0;
            int z=word>>8,rev=z<64,n=rev?64-z:z-63;
            if(!enc){
                /* Native input is a sum of clicks, not an acceleration factor.
                   Bound very large bursts to avoid skipping through the bank. */
                n+=delta>3?3:delta< -3?-3:delta;
                if(n>64)n=64;
                if(n<1)n=1;
            }else rev=delta>0;
            int next=rev?64-n:63+n;
            return next==z?0:(next<<8)-word;
        }
    }
    if(!smp_func_held&&!fine&&id>=205&&id<=262){
        u8 *kit=*(u8 *volatile *)0x800052a0u;
        int track=*(volatile u8 *)0x42431a6cu;
        if(kit&&track<16){
            u8 *s=kit+52+1163u*track;
            int t=s[SOUND_TYPE];
            if(t>=5&&t<=21)use=native_profile(t,id,s);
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
int smp_quant(u8 *s, int slot, int value, u32 id)
{
    if((s[SOUND_TYPE]==10||s[SOUND_TYPE]==5||s[SOUND_TYPE]==11||s[SOUND_TYPE]==12||s[SOUND_TYPE]==13||s[SOUND_TYPE]==14||s[SOUND_TYPE]==15||s[SOUND_TYPE]==16||s[SOUND_TYPE]==17||s[SOUND_TYPE]==18||s[SOUND_TYPE]==20||s[SOUND_TYPE]==21) && slot>=25 && slot<=64){
        /* Sample steps already include the correct direction and lock value.
           MIDI, program recall and kit writes use the original signed codes. */
        if(s[SOUND_TYPE]==15&&(id==drids[1]||id==drids[5]||id==drids[10]||id==drids[11]))return value<0?0:value>32512?32512:value;
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_sc __attribute__((section(".data.op8")))=0;
        for(int j=0;j<(s[SOUND_TYPE]==10?32:s[SOUND_TYPE]==15?12:s[SOUND_TYPE]==18?24:s[SOUND_TYPE]>=20?8:s[SOUND_TYPE]==17?18:16);j++)if(id==(s[SOUND_TYPE]==10?scids:s[SOUND_TYPE]==18?cyids:s[SOUND_TYPE]==17?spids:drids)[j]){
            if(op_event!=last_sc && smp_knob_d && smp_knob_code==(s[SOUND_TYPE]==15?(j==2?4:j==6?8:j==8?1:j==9?7:j+1):(j&7)+1) &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_sc=op_event;
                int old=(s[SOUND_VALUES+slot*2]<<8)|s[SOUND_VALUES+slot*2+1];
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                int twin=s[SOUND_TYPE]==15 || (s[SOUND_TYPE]==18&&(j==8||j==16));
                if(s[SOUND_TYPE]==18&&(j==3||j==11)){
                    int x=old>>8;
                    int next=smp_func_held?(dir>0?((x/16)+1)*16:((x+15)/16-1)*16):x+dir;
                    return next<0?0:next>127?32512:next<<8;
                }
                if(s[SOUND_TYPE]==18){
                    int z=old>>8;
                    if(j==18)return dir>0?32512:0;
                    if(j==19){int h=(z>>5)+dir;return h<0?0:h>3?32512:(h*42+(h==3))<<8;}
                    if(j==7||j==15)return value<0?0:value>2816?2816:value;
                    if(j==4||j==12)return value<0?0:value>32512?32512:value;
                    if(smp_func_held){
                        if(j==1||j==9||j==17)return snap_level(dir)<<8;
                        if(j==16){
                            int n=old-16384;
                            int k=dir>0?(n<0?(n+1)/3072:n/3024+1):(n>0?(n-1)/3024:n/3072-1);
                            return k>5?32512:k< -5?0:16384+k*(k>0?3024:3072);
                        }
                        if(j==5||j==6||j==13||j==14||j==20||j==22)return snap_signed(z,dir)<<8;
                        if(j==2||j==10||j==21||j==23)return snap_dial(z,dir)<<8;
                    }
                }
                if(s[SOUND_TYPE]==21 && j>=1 && j<=6){
                    int bit=(j==1||j==2||j==6)?12:13;
                    int step=(old>>bit)+dir,max=32767>>bit;
                    return step<0?0:(step>max?max:step)<<bit;
                }
                if(s[SOUND_TYPE]>=20 && j && smp_func_held){
                    if(j==7||j<=3)return snap_level(dir)<<8;
                    return snap_dial(old>>8,dir)<<8;
                }
                if(s[SOUND_TYPE]>=16 && j && !twin){
                    int x=old>>8;
                    if(smp_func_held){
                        if(s[SOUND_TYPE]==17&&j==17)return snap_dial(x,dir)<<8;
                        if(s[SOUND_TYPE]==17&&(j==4||j==5||j==16))return snap_signed(x,dir)<<8;
                        if(s[SOUND_TYPE]==16&&j>=8&&j<=11){
                            int q=(x*48+63)/127;
                            int k=dir>0?(q/12+1):((q-1)/12);
                            return (k>=4?127:k<=0?0:(k*127+2)/4)<<8;
                        }
                        if(s[SOUND_TYPE]==16 && j>=4&&j<=7)
                            return (dir>0?(x<42?42:x<84?84:127):(x>84?84:x>42?42:0))<<8;
                        if((s[SOUND_TYPE]==16&&j>=12)||(s[SOUND_TYPE]==17&&j>=7))return dir>0?25600:0;
                        return (dir>0?(x<64?64:127):(x>64?64:0))<<8;
                    }
                    int step=native_turn(id);
                    x+=step?step:dir;
                    return x<0?0:x>127?32512:x<<8;
                }
                if(s[SOUND_TYPE]==15 && j!=0 && j!=4){
                    int x=(old>>8)&127;
                    if(j==7)return dir>0?32512:0;
                    if(smp_func_held && (j==2||j==6))return (dir>0?(x<64?64:127):(x>64?64:0))<<8;
                    int step=native_turn(id);
                    x+=step?step:dir;
                    return x<0?0:x>127?32512:x<<8;
                }
                if(smp_func_held){
                    if(!j||twin)return snap_oct(old,64<<8,12<<8,5,dir);
                    int snapped=snap_sc(s[SOUND_TYPE],j,old>>8,dir);
                    if(snapped>=0)return snapped<<8;
                }
                int change=native_turn(id);
                if(!j||twin){
                    if(change){
                        int next=old+change;
                        return next<0?0:next>32512?32512:next;
                    }
                    int q=((old*100+128)>>8)-6400,n=q+dir*(speed<4?1:speed<8?5:10);
                    if(!smp_func_held&&q*n<0)n=0;
                    if(n< -6400)n=-6400;
                    if(n>6300)n=6300;
                    return ((n+6400)*256+50)/100;
                }
                int x=old>>8;
                if(s[SOUND_TYPE]==14 && j==2 && smp_func_held){
                    static const int oct[]={0,21,42,64,85,106,127};
                    int k=dir>0?0:6;
                    while(k+dir>=0 && k+dir<=6 && (oct[k]-x)*dir<=0)k+=dir;
                    return oct[k]<<8;
                }
                if(change)dir=change;
                if(s[SOUND_TYPE]==13 && j==1)return dir>0?32512:0;
                else if(s[SOUND_TYPE]==10 && (j==22||j==30)){
                    int k=(x<117?(x*11+63)/127:10+(x-114)/3)+dir;
                    if(k<0)k=0;
                    if(k>14)k=14;
                    x=k<=10?(k*127+5)/11:115+3*(k-10);
                }else if((s[SOUND_TYPE]==10?sctop[j]:(s[SOUND_TYPE]==14?j==8:j==1)?3:127)<127){
                    int span=s[SOUND_TYPE]==10?scspan[j]:127,top=(s[SOUND_TYPE]==10?sctop[j]:(s[SOUND_TYPE]==14?j==8:j==1)?3:127),k=(x*top+span/2)/span+dir;
                    if(k<0)k=0;
                    if(s[SOUND_TYPE]==5 && j==1){
                        if(x<22 && dir>0)k=1+dir;
                        if(k<1)k=1;
                    }
                    if(k>top)k=top;
                    x=(k*span+top/2)/top;
                }
                else {
                    if(change){x+=change;return x<0?0:x>127?32512:x<<8;}
                    int oldx=x;
                    int ratio=s[SOUND_TYPE]==10 && j==8;
                    int bipolar=(s[SOUND_TYPE]==14&&(j==6||j==14))||(s[SOUND_TYPE]==13&&j==8)||(s[SOUND_TYPE]==10 && (j==2||j==4||j==9||j==18||j==23||j==26||j==31));
                    x+=dir*(smp_func_held?16:(ratio||speed<8)?1:2);
                    if(!smp_func_held && bipolar && (oldx-64)*(x-64)<0)x=64;
                }
                return x<0?0:x>127?32512:x<<8;
            }
            return value<0?0:value>32512?32512:value;
        }
    }
    if(s[SOUND_TYPE]==9 && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_cz __attribute__((section(".data.op9")))=0;
        for(int j=0;j<40;j++)if(id==czids[j]){
            int lo=czlo[j],span=czspan[j],top=cztop[j];
            if(op_event!=last_cz && smp_knob_d && smp_knob_code==(j&7)+1 &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_cz=op_event;
                int x=czdecode(j,s[SOUND_VALUES+slot*2]);
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                int step=top<99?1:speed<8?1:2;
                if(smp_func_held&&top>=99)step=10;
                int change=native_turn(id);
                int v=x+(change?change:dir*step);
                if(smp_func_held){
                    if(j<2)return snap_wave(s[SOUND_VALUES+slot*2],32,dir)<<8;
                    if(j==4)v=snap_oct(x,24,12,2,dir);
                    if(j==5)v=snap_oct(x,36,12,3,dir);
                    if(j==6)v=dir>0?(x<60?60:120):(x>60?60:0);
                    if(j==7||j==8||j==9)v=snap_dial(x,dir);
                    if(j==10||j==11)v=snap_level(dir);
                }
                if(!change && j==6 && (x-60)*(v-60)<0)v=60;
                if(v<0)v=0;
                if(v>top)v=top;
                return (lo+(v*span+top/2)/top)<<8;
            }
            return value<(lo<<8)?lo<<8:value>((lo+span)<<8)?(lo+span)<<8:value;
        }
    }
    if(s[SOUND_TYPE]==8 && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_ch __attribute__((section(".data.op10")))=0;
        for(int j=0;j<32;j++)if(id==chids[j]){
            int span=chspan[j],top=chtop[j];
            if(op_event!=last_ch && smp_knob_d && smp_knob_code==(j&7)+1 &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_ch=op_event;
                int dest=chdecode(28,s[SOUND_VALUES+2*chslots[28]]);
                int x=chdecode(j,s[SOUND_VALUES+slot*2]);
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                int pitch=chpitch(j,dest);
                int step=top<127||pitch?1:speed<8?1:2;
                if(smp_func_held && (j==8 || (j>=24&&j<28&&!dest)))
                    return snap_wave(s[SOUND_VALUES+slot*2],7,dir)<<8;
                if(smp_func_held && top==127){
                    if(pitch)return snap_oct(x,64,12,5,dir)<<8;
                    if(j==3||j==7||j==10||j==15)return snap_level(dir)<<8;
                    if(j==14)step=16;
                    else return snap_dial(x,dir)<<8;
                }
                int change=native_turn(id);
                int v=x+(change?change:dir*step);
                if(j>=24&&j<28&&!dest){
                    int q=(x*7+63)/127+(change?change:dir);
                    if(q<0)q=0;
                    if(q>7)q=7;
                    v=(q*127+3)/7;
                }
                if(v<0)v=0;
                if(v>top)v=top;
                return ((v*span+top/2)/top)<<8;
            }
            return value<0?0:value>(span<<8)?span<<8:value;
        }
    }
    if(s[SOUND_TYPE]==6 && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 used __attribute__((section(".data.op11")))=0;
        int old=*(volatile u16 *)(s+SOUND_VALUES+slot*2);
        const int w=0;
        for(int j=0;j<(w?22:48);j++)if(id==(w?wids[j]:opids[j])){
            int wave=j>=40 && j<44;
            int lo=j<40?oplo[j]:0, span=j<40?opspan[j]:127;
            int top=j<40?optop[j]:(wave?9:127);
            if(w){lo=0;span=j==16?3:127;top=span;}
            int x=j<40?old>>8:old&127;
            if(j>=44)x^=64;
            int v=value<0?0:value>>8;
            if(op_event!=used && smp_knob_d && smp_knob_code==(!w&&j<8?opknobs[j]:(j&7))+1 &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                used=op_event;
                int dir=smp_knob_d>0?1:-1;
                int change=native_turn(id);
                if(change && w && (j==8||j==15)){
                    int next=old+change;
                    return next<0?0:next>32512?32512:next;
                }
                if(change && top==127)v=x+change;
                else if(!w && smp_func_held && j>=8 && j<40 && (j&7)==1 &&
                   2*(s[SOUND_VALUES+2*op_param_slots[j-1]]-oplo[j-1])<opspan[j-1]){
                    v=snap_ratio(x,dir);
                }else if(w && (j==8||j==15)){
                    int q=(old*100+128)>>8;
                    if(smp_func_held)return snap_oct(old,64<<8,12<<8,5,dir);
                    else{
                        int speed=smp_knob_d*dir;
                        int step=speed<4?1:speed<8?5:10;
                        int next=q+dir*step;
                        if((q<6400&&next>6400)||(q>6400&&next<6400))next=6400;
                        q=next;
                    }
                    if(q<0)q=0;
                    if(q>12700)q=12700;
                    return (q*256+50)/100;
                }else if(w && j==0 && smp_func_held){
                    v=dir>0?127:0;
                    for(int i=0;i<8;i++){
                        int q=wsteps[dir>0?i:7-i];
                        if((q-x)*dir>0){v=q;break;}
                    }
                }else if(w && j==6 && smp_func_held){
                    v=dir>0?(x<32?32:x<64?64:x<96?96:127):(x>96?96:x>64?64:x>32?32:0);
                }else if(w && j==12 && smp_func_held){
                    v=dir>0?(x<42?42:x<84?84:127):(x>84?84:x>42?42:0);
                }else if(w && j==9 && smp_func_held){
                    v=dir>0?127:0;
                    for(int i=0;i<8;i++){
                        int q=((dir>0?i:7-i)*127+3)/7;
                        if((q-x)*dir>0){v=q;break;}
                    }
                }else if(w && smp_func_held && j!=16){
                    if(j==3||j==4||j==18||j==19)v=snap_signed(x,dir);
                    else if(j==7||j==10||j==14)v=snap_level(dir);
                    else v=snap_dial(x,dir);
                }else if(!w && smp_func_held && j>=44)v=snap_signed(x,dir);
                else if(!w && smp_func_held && j>=8 && j<40 && (j&7)==3)v=snap_level(dir);
                else if(!w && smp_func_held && (j==4||(j>=8 && j<40 && (j&7)==2))){
                    /* DTUN and FIN have a nonlinear cents display. */
                    int mid=lo+(span+1)/2;
                    v=dir>0?(x<mid?mid:lo+span):(x>mid?mid:lo);
                }else if(!w && smp_func_held && (j==1||j==5)){
                    int q=snap_dial(((x-lo)*127+span/2)/span,dir);
                    v=lo+(q*span+63)/127;
                }else if(wave)v=x+(change?change:dir);
                else if(top<=11){
                    int q=((x-lo)*top+span/2)/span+(change?change:dir);
                    if(q<0)q=0;
                    if(q>top)q=top;
                    v=lo+(q*span+top/2)/top;
                }else{
                    int step=smp_knob_d*dir;
                    /* Fixed frequency and ratio must not skip adjacent values. */
                    int freq=!w && j>=8 && j<40 && (j&7)==1;
                    step=freq||step<8?1:2;
                    v=x+dir*step;
                    int center=w && (j==3||j==4||j==6||j==13||j==14||j==18||j==19);
                    if(!w && (j==4 || (j>=8 && j<40 && (j&7)==2)))center=1;
                    if((j>=44||center) && ((x<64 && v>64)||(x>64 && v<64)))v=64;
                }
            }
            if(w && (j==8||j==15))return value<0?0:value>32512?32512:value;
            if(v<lo)v=lo;
            if(v>lo+span)v=lo+span;
            if(w)return v<<8;
            if(j>=44)v^=64;
            if(j>=40)return (old&0x7f00)|(v>top?top:v);
            for(int i=0;i<8;i++)if(slot==opslots[i])return (v<<8)|(old&127);
            return v<<8;
        }
    }

    int fk = func_kind(s, slot, id);
    int old0 = *(volatile u16 *)(s + SOUND_VALUES + 2 * slot);
    if (fk == F_NONE)
        return old0;
    return value;
}

/* -- the header's text -------------------------------------------------------------------- */

static void put(char *buf, const char *s, int max)
{
    int k = 0;
    while (k < max && s[k]) {
        buf[k] = s[k];
        k++;
    }
    buf[k] = 0;
}

static void put_num(char *buf, int v)
{
    char t[8];
    int n = 0, neg = v < 0;
    if (neg) v = -v;
    do {
        t[n++] = '0' + v % 10;
        v /= 10;
    } while (v && n < 6);
    int k = 0;
    if (neg) buf[k++] = '-';
    while (n)
        buf[k++] = t[--n];
    buf[k] = 0;
}

static int coarse(int v, u32 id)
{
    return ((v >> 8) & 0xFF) - RECORD_LO(id);
}

static int steps_at(int v, const unsigned char *steps)
{
    int k = 0;
    while (k < 7 && v >= steps[k])
        k++;
    return k;
}

static void f_play(int v, char *buf)
{
    static const char *n[4] = {"REV", "REV LOOP", "FWD LOOP", "FWD"};
    int c = coarse(v, SMP_PLAY_REC) >> 5;
    put(buf, n[c > 3 ? 3 : c], 9);
}

static void f_mode(int v, char *buf)
{
    static const char *n[4] = {"REV", "REV LOOP", "FWD LOOP", "FWD"};
    int c = coarse(v, SMP_MODE_REC) >> 5;
    put(buf, n[c > 3 ? 3 : c], 9);
}

static void f_bars(int v, char *buf)
{
    put(buf, smp_bars[steps_at(coarse(v, SMP_BARS_REC), smp_bars_steps)], 4);
}

static void f_seg(int v, char *buf)
{
    int n = 32 >> steps_at(coarse(v, SMP_SEG_REC), smp_seg_steps);   /* v0.18: 1/32, 1/16, 1/8 (the DT2's) */
    if (n == 1) {
        put(buf, "1", 2);
        return;
    }
    buf[0] = '1';
    buf[1] = '/';
    put_num(buf + 2, n);
}

static void f_grid(int v, char *buf)
{
    int g = coarse(v, SMP_GRID_REC) / 24;
    put_num(buf, smp_grids[g > 4 ? 4 : g]);
}

static void f_samp(int v, char *buf)
{
    int s = coarse(v, SMP_SAMP_REC);
    if (s <= 0) {
        put(buf, "OFF", 4);
        return;
    }
    int n = smp_count();
    if (n >= 0 && s <= n) {                     /* your samples: their names */
        const char *nm = smp_name(s - 1);
        if (nm[0]) {
            put(buf, nm, 7);
            return;
        }
    }
    put_num(buf, s);                            /* nothing there (v0.20: no test sounds) */
}

static void f_slce(int v, char *buf)            /* GRID's SLCE: NOTE, then 1..63 (v0.18, the DT2's) */
{
    int s = coarse(v, SMP_SLICE_ID) >> 1;
    if (s <= 0)
        put(buf, "NOTE", 4);
    else
        put_num(buf, s);
}

static void f_slen(int v, char *buf)            /* GRID's LEN: how many slices, 1..64 */
{
    put_num(buf, (coarse(v, SMP_SLEN_ID) >> 1) + 1);
}

static void f_buf(int v, char *buf)             /* v0.49 FLEX's BUF: 01..08, an eighth of the knob each */
{
    extern unsigned int rt_buf_value(unsigned int v);
    unsigned int b = rt_buf_value((unsigned int)(v >> 8) & 0xFFu) + 1u;
    buf[0] = '0';
    buf[1] = (char)('0' + b);
    buf[2] = 0;
}

/* v0.47: the Monomachine's TUNE as a signed knob, -64..+63 (0 in tune, 32 a semitone),
 * not stock's percentage of the record it sits on */
static void f_mtune(int v, char *buf)
{
    int k = mnm_kn(MNM_TUNE_J, (v >> 8) & 0xFF) - 64;
    if (k > 0) {
        buf[0] = '+';
        put_num(buf + 1, k);
    } else
        put_num(buf, k);
}

/* the records whose text is ours on a sample machine's track; 239, SLCE's and LEN's
 * records only on GRID's (ONESHOT's STRT, LOOP and CFAD are the same records) */
static const u16 fmt_ids[] = {SMP_PLAY_REC, SMP_MODE_REC, SMP_BARS_REC, SMP_SEG_REC, SMP_GRID_REC,
                              SMP_SAMP_REC, SMP_SLICE_ID, SMP_SLEN_ID, SMP_BUF_ID, MNM_TUNE_REC};
static void (*const fmt_fns[])(int, char *) = {f_play, f_mode, f_bars, f_seg, f_grid, f_samp,
                                               f_slce, f_slen, f_buf, f_mtune};   /* (v0.22: the recorder's are a screen's now) */
#define NFMT (int)(sizeof fmt_ids / sizeof fmt_ids[0])
static void *stock_fmt[NFMT] __attribute__((section(".data.op17")));
static int fmt_saved __attribute__((section(".data.op18"))) = 0;

void smp_fine(int kind);

/* from wr_names, when the active track's machine changes: KIND as is_wr answers it
 * (SMP_KIND0.. for the sample machines) */
void smp_formats(int kind)
{
    if (!fmt_saved) {
        for (int k = 0; k < NFMT; k++)
            stock_fmt[k] = RECORD_FMT(fmt_ids[k]);
        fmt_saved = 1;
    }
    int smp = SMP_IDX(kind) >= 0;   /* (v0.26: 10.. the Monomachine's; v0.44: 13 BOUNCE) */
    for (int k = 0; k < NFMT; k++) {
        void *f = stock_fmt[k];
        if (fmt_ids[k] == MNM_TUNE_REC) {       /* v0.47: on a Monomachine machine's track only */
            RECORD_FMT(fmt_ids[k]) = mnm_index(kind) > 0 ? (void *)fmt_fns[k] : f;
            continue;
        }
        int grid_only = fmt_ids[k] == SMP_GRID_REC;
        int slices = fmt_ids[k] == SMP_SLICE_ID || fmt_ids[k] == SMP_SLEN_ID;  /* GRID's, SLICE's */
        if (smp && (!grid_only || kind == SMP_GRID_KIND)
            && (!slices || kind == SMP_GRID_KIND || kind == SMP_SLICE_KIND)
            && (fmt_ids[k] != SMP_MODE_REC || kind == SMP_WERP_KIND)
            && (fmt_ids[k] != SMP_BUF_ID || kind == SMP_BOUNCE_KIND))     /* v0.46: 244 is stock's elsewhere */
            f = (void *)fmt_fns[k];
        RECORD_FMT(fmt_ids[k]) = f;
    }
    smp_fine(kind);
}

/* v0.48 (impbox, the owner: "exact dt2"): STRT, LEN and LOOP as the DT2's own controls.
 * Its 1.17 OS gives them fine-resolution records (range 0x7800 = 120.00, LEN's default
 * 120.00, the fine flag set), so the knob moves in 1/256 and the screen shows 0.00..120.00.
 * The DN2's own fine controls (FREQ, record 36) are the reference: while the active track is
 * ONESHOT (all three), STRETCH, REPITCH or BOUNCE (STRT and LEN), records 239/258/257 get
 * that range, default and flag, FREQ's value type (the 4 words at +4 of its runtime entry,
 * which the knob step 0x4011336e reads: 1/256 a count, push for whole steps) and FREQ's
 * two-decimal formatter (0x400e2ef6, generic); otherwise the stock words go back, so
 * WaveTone, GRID and SLICE see exactly what they had. To pull this out: drop the call above
 * (the records are never touched) and ctl_pos in dnfw.sampler.program (back to ctl). */
#define POS_RANGE 0x7800
#define FINE_REF 36u                            /* FREQ: stock's fine unipolar control */
#define REC_W(id) ((int *)(0x468FFFCCu + 60u * (id)))
#define ENTRY_TYPE(id) ((u32 *)(0x4243325Cu + 68u * (id) + 4u))   /* the value type, 4 words */
static const u16 pos_ids[3] = {SMP_STRT_ID, SMP_LEN_ID, SMP_LOOP_ID};
static int pos_rec[3][3] __attribute__((section(".data.op19")));   /* stock range, default, flag */
static u32 pos_type[3][4] __attribute__((section(".data.op20")));
static void *pos_fmt[3] __attribute__((section(".data.op21")));
static int pos_saved __attribute__((section(".data.op22"))) = 0;
int smp_fine_on __attribute__((section(".data.op23"))) = 0;   /* which of the three are fine now (bits) */

int smp_fine_mask(int kind)
{
    if (kind == SMP_KIND0)
        return 7;                               /* ONESHOT: STRT, LEN, LOOP */
    if (kind == SMP_STRETCH_KIND || kind == SMP_REPITCH_KIND || kind == SMP_BOUNCE_KIND)
        return 3;                               /* STRT, LEN */
    return 0;
}

void smp_fine(int kind)
{
    if (!pos_saved) {
        for (int k = 0; k < 3; k++) {
            int *r = REC_W(pos_ids[k]);
            pos_rec[k][0] = r[3];
            pos_rec[k][1] = r[4];
            pos_rec[k][2] = r[5];
            for (int j = 0; j < 4; j++)
                pos_type[k][j] = ENTRY_TYPE(pos_ids[k])[j];
            pos_fmt[k] = RECORD_FMT(pos_ids[k]);
        }
        pos_saved = 1;
    }
    int mask = smp_fine_mask(kind);
    for (int k = 0; k < 3; k++) {
        u32 id = pos_ids[k];
        int *r = REC_W(id);
        if (mask & (1 << k)) {
            r[3] = POS_RANGE;
            r[4] = id == SMP_LEN_ID ? POS_RANGE : 0;
            r[5] = REC_W(FINE_REF)[5];
            for (int j = 0; j < 4; j++)
                ENTRY_TYPE(id)[j] = ENTRY_TYPE(FINE_REF)[j];
            RECORD_FMT(id) = RECORD_FMT(FINE_REF);
        } else if (smp_fine_on & (1 << k)) {
            r[3] = pos_rec[k][0];
            r[4] = pos_rec[k][1];
            r[5] = pos_rec[k][2];
            for (int j = 0; j < 4; j++)
                ENTRY_TYPE(id)[j] = pos_type[k][j];
            if (RECORD_FMT(id) == RECORD_FMT(FINE_REF))
                RECORD_FMT(id) = pos_fmt[k];    /* (smp_formats has set GRID's/SLICE's own) */
        }
    }
    smp_fine_on = mask;
}
