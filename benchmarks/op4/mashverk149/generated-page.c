/* The SYN pages of our machines on the ColdFire: PERC (type 5, docs/perc.md),
 * RESONATOR (6) and CZ (7). (v0.45: the TYPE cell of PING's filter page went with PING.)
 *
 * The layout is Tonverk's Wavefinder page (User Manual OS 1.4.1, p. 94), on a screen of
 * the same size, drawn with our own widgets: encoders A..D are a strip above a picture,
 * E..H a strip below it, and each control is its label with a small indicator, not a
 * dial. (Waverider, type 5 until v0.11, drew its wave there; PERC draws its machine's
 * name.) `docs/waverider-m7-pages.md`, "M8.1".
 *
 * Entered from `wr_grid` (dnfw.waverider.pages) in place of the stock grid
 * `0x40017428(view, canvas)`, on one of our tracks only. It keeps the grid's own
 * tail: the level meter on the left (`view->vtable[184]`) and the page dots on
 * the right (`0x4006598a`). The encoders, the value line in the header, p-locks
 * and SAVE/LOAD are untouched: they go through the page descriptor's record ids,
 * which stay WaveTone's.
 *
 * Coordinates are the canvas's own: 128 x 64, y counting up from the bottom
 * edge (the SYN page's blits place cell row 0 at y 34..51). The header takes
 * the top ten rows, the level meter and track box the left 18 columns.
 *
 * One subject: drawing the page. What the controls are is `wr_gen.h`, generated
 * from dnfw.waverider.pages.
 */
#include "wr_gen.h"
static const unsigned short buids139[2]={252,256};
static const unsigned short spids[18]={207,212,245,252,253,254,255,256,257,258,260,261,262,227,228,229,238,237};
static const unsigned short cyids[24]={207,256,245,212,257,258,260,261,262,227,228,229,230,231,232,248,233,253,236,247,252,255,234,208};

typedef unsigned int u32;
typedef unsigned char u8;

#define GET_VALUE  ((int (*)(void *, u32, u8 *))0x4006538E)   /* (view, id, &flag) */
#define SET_PIXEL  ((void (*)(void *, int, int, int))0x40113B90)  /* (canvas, x, y, on) */
#define TEXT       ((void (*)(void *, u32, int, int, int, const char *, ...))0x4011545C)
#define PAGE_COUNT ((int (*)(void *))0x400173CA)
#define PAGE_DOTS  ((void (*)(void *, void *, int, int, int))0x4006598A)
#define IS_DIRTY   ((int (*)(void *))0x4011D2F4u)               /* screen: a redraw due? */
#define SET_DIRTY  ((void (*)(void *))0x4011D2FEu)              /* screen: ask for one */
#define FRAMES_NOW (*(volatile u32 *)0x4058E8D4u)               /* 1,500 a second */
#define REC_REDRAW 60u                                          /* the recorder's: 25 a second */
#define PH_REDRAW 40u                                           /* v0.40: a playhead's, 37 a second at most */
#define FONT       0x44507ED8u                                  /* the grid's label font */
#define CENTRED    2                                            /* TEXT flag: x is the centre */

/* a parameter record: +8 min, +12 max, +16 default (TUN1: 0x400, 0x7c00, 0x4000) */
#define RECORD(id) ((const int *)(0x468FFFCCu + 60u * (id)))

/* W2: the record's name pointers, as every stock reader takes them (0x401f7f94 +
 * 60 id, then +0x28 the long name, +0x30 the short one: getLongName 0x400365c8,
 * getShortName 0x400372da, and the eleven places that read +0x30 directly, among
 * them the LFO destination list's row label 0x40105b72) */
#define NAME_LONG(id)  (*(const char **)(0x468FFFCCu + 60u * (id) + 0x28u))
#define NAME_SHORT(id) (*(const char **)(0x468FFFCCu + 60u * (id) + 0x30u))
#define KIT_POINTER (*(unsigned char *volatile *)0x800052A0u)
#define UI_TRACK    (*(volatile u8 *)0x42431A6Cu)

/* the strips: four columns of 25 across x 22..121 */
#define COL0  22
#define COLW  25
#define TOP_LABEL_Y 46
#define TOP_BAR_Y   43
#define BOT_BAR_Y   9
#define BOT_LABEL_Y 1
#define BAR_HALF    10

/* the wave, and the position bar under it */
#define WAVE_X  24
#define WAVE_CY 28
#define WAVE_AMP 11
#define POS_Y   15
#define CURSOR_Y (POS_Y - 2)    /* the LFO's position cursor: under the bar (owner) */
#define MARK    3

#define WR_WIDTH 96              /* the picture's width, from WAVE_X */

/* is the active track one of ours? (pages.is_wr's test: the active track's sound,
 * [0x800052a0] + 52 + 1163 t, has machine type 5..12 at +0xDE) -> 1 PERC,
 * 2 RESONATOR, 3 CZ, 4..8 the sample machines (types 8..12, docs/sampler.md), 0 none */
static int wr_active(void)
{
    u8 t = UI_TRACK;
    unsigned char *kit = KIT_POINTER;
    if (t > 15 || !kit)
        return 0;
    signed char m = (signed char)kit[52u + 1163u * t + 0xDEu];
    if(m==5){return 9;}if(m>=13&&m<=21){return m-3;}
    return m >= 5 && m <= 15 ? m - 4 : 0;   /* v0.19: 13 SLICE; v0.26: the Monomachine's 14.. */
}

/* v0.22: the LFOs' destination list (0x4003951e) asks each of the track's 101 slots'
 * record for its modulation mask (0x400dc30e) and lists it if the LFO's bit is set. On a
 * track of ours, a WaveTone record our machine does not use (its name made "-" by
 * wr_names) answers 0, and is left out of the list. Every other record, and every other
 * track, as stock. */
#define STOCK_MASK ((u32 (*)(u32))0x400DC30Eu)
u32 wr_lfo_mask(u32 rec)
{
    if(wr_active()==3)for(int j=0;j<48;j++)if(rec==opids[j])return 0;
    if(rec==349) return KIT_POINTER && UI_TRACK<16 && KIT_POINTER[52u+1163u*UI_TRACK+222u]==1 ? 0x1e00u : 0;
    if(wr_active()>=6){
        for(int j=0;j<(wr_active()==6?32:wr_active()>=17?8:wr_active()==16?2:wr_active()==15?24:wr_active()==14?18:wr_active()==12?12:16);j++)if(rec==(wr_active()==6?scids:wr_active()==16?buids139:wr_active()==15?cyids:wr_active()==14?spids:drids)[j])return 0x1e00u;
        for(int j=0;j<48;j++)if(rec==opids[j])return 0;
    }
    if(wr_active()==5){for(int j=0;j<48;j++)if(rec==opids[j])return j<40?0x1e00u:0;}
    if(wr_active()>=3){
        for(int j=0;j<(32);j++)if(rec==(chids)[j])return 0x1e00u;
        for(int j=0;j<48;j++)if(rec==opids[j])return 0;
    }
    if(wr_active()==2) for(int j=0;j<48;j++) if(rec==opids[j])return j<40?0x1e00u:0;
    if (rec >= 238u && rec <= 262u && wr_active()) {
        const char *sh = NAME_SHORT(rec);
        if (sh && sh[0] == '-' && sh[1] == 0)
            return 0;
    }
    return STOCK_MASK(rec);
}

/* TYPE's value (0..0x7f00) -> the machine, as the DSP reads it (dnfw.perc.program) */
static int perc_of(int v)
{
    v >>= 8;
    if (v < 0) v = 0;
    if (v > 127) v = 127;
    return v>=53 ? PERC_N-1 : (v*34)>>7;
}

/* the machine the PERC page last read from TYPE (GET_VALUE, as the page draws it). v0.11
 * read the sound's target array instead, and on the instrument that did not follow TYPE:
 * every machine kept one set of names. */
static int perc_seen __attribute__((section(".data"))) = 0;

/* v0.35: the names follow the ACTIVE track's TYPE, read from its sound in the kit (the value
 * word at +0x14 + 2 slot, as smp_quant reads and the setter writes it). perc_seen alone was
 * the last PERC page drawn: on a stock page (the LFO's), TRK to another PERC track left the
 * first track's names on the DEST list and the header (B10, a tester, v0.30+). The page
 * draw still reads its own view's TYPE (GET_VALUE). */
static int perc_type(void)
{
    u8 t = UI_TRACK;
    unsigned char *kit = KIT_POINTER;
    if (t > 15 || !kit)
        return perc_seen;
    return perc_of((int)*(volatile unsigned short *)(kit + 52u + 1163u * t + 0x14u + 2u * PERC_TYPE_SLOT));
}

/* While the active track is one of ours, WaveTone's records carry our names, so the LFO
 * and modulation destination lists, the LFO page's DEST field, the header's parameter
 * line and our own page all say what the record does on this machine; as soon as it is
 * not, the stock pointers go back. On a PERC track the parameters' names follow TYPE
 * (perc_short / perc_long). Only the two name pointers of the records in wr_named_ids are
 * written, and only on a change. The table is in RAM, and ACR0 (0x4007e020, set at
 * 0x40000564) leaves 0x40000000-0x47ffffff writable: its W bit is clear. */
static const char *stock_long[WR_NAMED] __attribute__((section(".data")));
static const char *stock_short[WR_NAMED] __attribute__((section(".data")));
static const unsigned op_hz[]={10,11,12,13,15,16,18,20,22,24,26,29,32,35,39,42,47,52,57,62,69,76,83,92,101,111,123,135,149,164,180,199,219,241,265,292,322,354,390,430,473,521,574,632,696,767,844,930,1024,1127,1241,1367,1506,1658,1826,2011,2214,2438,2685,2957,3256,3586,3949,4349,4789,5274,5808,6396,7043,7756,8541,9406,10358,11406,12561,13833,15233,16775,18473,20343,22403,24671,27168,29918,32947,36282,39955,44000,48405,53251,58583,64448,70901,77999,85808,94399,103850,114248,125686,138269,152113,167342,184096,202527,222804,245111,269651,296648,326348,359021,394966,434509,478012,525869,578519,636439,700158,770257,847374,932212,1025543,1128219,1241174,1365439,1502144,1652537,1817986,2000000};
static const u8 op_routes[][5]={{2,4,8,0,1},{2,12,0,0,1},{10,4,0,0,1},{6,8,8,0,1},{2,0,8,0,5},{8,8,8,0,7},{0,0,8,0,7},{0,0,0,0,15},{0,4,8,0,3},{14,0,0,0,1},{4,4,8,0,3},{0,12,0,0,3}};
static const unsigned short op_cut[]={20,22,25,28,31,35,39,43,48,54,60,67,75,83,93,104,116,129,144,161,179,200,223,249,278,310,346,386,431,481,537,599,668,746,832,928,1036,1156,1290,1439,1606,1792,2000,2232,2490,2779,3101,3460,3861,4309,4808,5365,5987,6681,7455,8319,9283,10359,11559,12899,14394,16062,17923,20000,0,20,22,25,28,31,35,39,44,49,55,61,68,76,85,95,106,119,133,149,166,186,208,232,259,290,324,362,405,453,506,566,632,707,790,883,988,1104,1234,1380,1542,1724,1927,2154,2408,2692,3009,3364,3760,4203,4699,5253,5872,6564,7337,8202,9169,10250,11458,12808,14318,16005,17891,20000};
int ep_group(int t){
 if(t==20||t==21)return 4;
 if(t==19)return 2;
 if(t<0||t>18)return 0;
 if(t<4)return 1;
 if(t==4)return 2;
 return t==5||t==11||t==12||t==14?3:4;
}
/* ColdFire only. Raw frame and p-lock slot IDs remain the HW1 ones. */
static int op_decode(int j,int word){
    int x=(word>>8)-(int)oplo[j];
    if(x<0)x=0;
    if(x>opspan[j])x=opspan[j];
    return (x*optop[j]+opspan[j]/2)/opspan[j];
}
static const char *const op_wave[]={"SIN","TRI","SAW","SQR","HALF","ABS","P25","P12","NOIS","PINK"};
static const char *const op_phase[]={"ALL","CAR","MOD","FREE","RAND"};
static const char *const op_env[]={"OFF","ON","AUTO"};
static void op_text(int j,int v,int fixed,char *dst){
    const char *s=0;
    int dec=0;
    if(j>=44){
        if(v==64){dst[0]='O';dst[1]='F';dst[2]='F';dst[3]=0;return;}
        *dst++=v<64?'L':'H';
        v=v<64?64-v:v-64;
    }
    if(j==0)v++;
    if(j==2){dst[0]='A'+v;dst[1]=0;return;}
    if(j==3)s=op_phase[v];
    if(j==7)s=op_env[v];
    if(j>=40 && j<44)s=op_wave[v>9?9:v];
    if(j>=8 && j<40){
        if(!(j&7))s=fixed?"FIX":"RAT";
        if((j&7)==1){
            if(fixed){
                v=op_hz[v]; /* hundredths Hz */
                if(v<1000)dec=2;
                else if(v<10000){v=(v+5)/10;dec=1;}
                else v=(v+50)/100;
            }else{v=(v+1)*25;dec=2;}
        }
    }
    if(s){while(*s)*dst++=*s++;*dst=0;return;}
    if(j==4 || (j>=8 && j<40 && (j&7)==2)){
        int n=v-64;
        if(n)*dst++=n<0?'-':'+';
        v=n<0?-n:n;
        if(v>32){int d=n<0?32:31;v=32+((v-32)*68+d/2)/d;}
    }
    char tmp[9];int k=0;
    do{
        if(dec && k==dec)tmp[k++]='.';
        tmp[k++]=(char)('0'+v%10);v/=10;
    }while(v || (dec && k<=dec+1));
    while(k)*dst++=tmp[--k];
    *dst=0;
}
static int wvalue(int j,int word){
    if(j==8||j==15)return ((word*100+128)>>8)-6400;
    int x=(word>>8)&127;
    int max=j==16?3:127;
    return x>max?max:x;
}
static void wtext(int j,int x,char *d){
    static const char *const folds[]={"TRI","SIN","WRAP","RECT"};
    const char *s=0;
    if(j==16)s=folds[x];
    if(!j)for(int k=0;k<8;k++)if(x==wsteps[k]){s=wbase[k];break;}
    if(j==12)s=x==0?"SIN":x==42?"TRI":x==84?"SAW":x==127?"SQR":0;
    if(s){while(*s)*d++=*s++;*d=0;return;}
    if(j==8||j==15){
        if(x<0){*d++='-';x=-x;}
        if(x>=1000)*d++='0'+x/1000;
        *d++='0'+x/100%10;*d++='.';*d++='0'+x/10%10;*d++='0'+x%10;*d=0;return;
    }
    if(j==6){
        int a=x-64,n=a<0?(-a*500+32)/64:(a*500+31)/63;
        if(a)*d++=a<0?'-':'+';
        *d++='0';*d++='.';*d++='0'+n/100;*d++='0'+n/10%10;*d++='0'+n%10;*d=0;return;
    }
    if(j==9){
        int n=(wsync342(x)*100+171)/342;
        *d++='0'+n/100;*d++='.';*d++='0'+n/10%10;*d++='0'+n%10;*d=0;return;
    }
    if(j==3||j==4||j==18||j==19){
        x-=64;
        if(x<0){*d++='-';x=-x;}else if(x)*d++='+';
    }
    if(x>=100)*d++='0'+x/100;
    if(x>=10)*d++='0'+x/10%10;
    *d++='0'+x%10;*d=0;
}
static void drtext(int d,int j,int word,char *dst){
 int x=(word>>8)&127;
 if(!j){wtext(8,((word*100+128)>>8)-6400,dst);return;}
 if(d==4){
  if(j==8){const char *s=drmodels[4][(x*3+63)/127];while(*s)*dst++=*s++;*dst=0;return;}
  if(j==6){wtext(3,x,dst);return;}
  if(j==14){int a=x-64;wtext(3,64+(a<0?-((-a*24+32)/64):(a*24+31)/63),dst);return;}
  /* The DSP maps the 128 positions to time and click frequency. */
  wtext(2,x,dst);return;
 }
 if(d==3 && j==8){wtext(3,x,dst);return;}
 if(d==3 && j==1){dst[0]=x<64?'R':'W';dst[1]=0;return;}
 if(j==1){
  const char *s=drmodels[d][(x*3+63)/127];
  while(*s)*dst++=*s++;
  *dst=0;return;
 }
 wtext(2,x,dst);
}
static int scdecode(int j,int word){
 int x=(word>>8)&127;
 if(j==22||j==30)return x<117?(x*11+63)/127:10+(x-114)/3;
 int val=(x*sctop[j]+scspan[j]/2)/scspan[j];
 return val>sctop[j]?sctop[j]:val;
}
static void sctext(int j,int word,char *dst){
 if(!j){wtext(8,((word*100+128)>>8)-6400,dst);return;}
 int val=scdecode(j,word);
 if(j>=16){
    static const char *const cm[]={"OFF","TRIG","GATE","LOOP"},*const rm[]={"OFF","TRIG","STEP","SMTH","WALK"};
    static const char *const target[]={"OFF","FLD","BIA","SFT","MIX","FM","AM","TIM","MOD","TUN","LEV","RAT","RATQ","FIN","SYM"};
    const char *s=j==19?cm[val]:j==27?rm[val]:j==21?(val?"ON":"OFF"):j==29?(val?"CRV":"INT"):(j==22||j==30)?target[val]:0;
    if(s){while(*s)*dst++=*s++;*dst=0;return;}
    if(j==18||j==23||j==26||j==31){wtext(3,val,dst);return;}
 }
 if(j==2||j==4||j==9){wtext(3,val,dst);return;}
 if(j==8){wtext(8,(val+1)*25,dst);return;}
 if(j==1||j==10||j==11){
  static const char *const wave[]={"SIN","TRI","SAW","SQR"};
  const char *s=j==11?(val?"LOW":"AUD"):wave[val];
  while(*s)*dst++=*s++;
  *dst=0;return;
 }
 wtext(2,val,dst);
}
static const char *const twfull[]={"Tune 1","Sample 1","Filter 1","Decay 1","Tune 2","Sample 2","Sample Balance","Loop 2","Pitch Variation","Layer Probability","Layer Mode","Trigger Rate"};
static const char *const twshort[]={"TUN1","SMP1","FLT1","DEC1","TUN2","SMP2","MIX","LOOP","VAR","PROB","MODE","RATE"};
static void twtext(int j,int word,char *dst){
    int x=(word>>8)&127;
    if(!j||j==4){wtext(8,((word*100+128)>>8)-6400,dst);return;}
    if(j==1||j==5){
        int n=x<64?64-x:x-63;
        *dst++='0'+n/10;*dst++='0'+n%10;*dst++=' ';
        const char *r=x<64?"REV":"FWD";
        while(*r)*dst++=*r++;
        *dst=0;return;
    }
    if(j==10){const char *s=x<32?"MIX":x<96?"ALT":"PRB";while(*s)*dst++=*s++;*dst=0;return;}
    if(j==11){wtext(2,1+(x>>3),dst);return;}
    if(j==9){wtext(2,(x*100+63)/127,dst);while(*dst)dst++;*dst++='%';*dst=0;return;}
    if(j==8){wtext(2,x,dst);return;}
    if(j==7){*dst++='O';*dst++=x>=64?'N':'F';if(x<64)*dst++='F';*dst=0;return;}
    wtext(j==2||j==6?3:2,x,dst);
}
static const char *const vs_short[3][24]={
 {"TUN","X","Y","DET","W.A","W.B","W.C","W.D","INTA","INTB","INTC","INTD","LV.A","LV.B","LV.C","LV.D"},
 {"TUN","CTR","WID","AMT","ODD","TLT","INH","LEV","H1","H2","H3","H4","H5","H6","H7","H8","SHFT","COMB"},{"TUNE","LEV","POS","SLOT","SPD","ALEV","APOS","ANIM","TUNE","LEV","POS","SLOT","SPD","ALEV","APOS","ANIM","TUNE","LEV","SYNC","WAV","WRP1","SLW1","WRP2","SLW2"}};
static const char *const vs_long[3][24]={
 {"Tune","Vector X","Vector Y","Detune","Wave A","Wave B","Wave C","Wave D","Interval A","Interval B","Interval C","Interval D","Level A","Level B","Level C","Level D"},
 {"Tune","Spectral Center","Bandwidth","Focus Amount","Odd Even Balance","Spectral Tilt","Inharmonicity","Level","Fundamental","Harmonic 2","Harmonic 3","Harmonic 4","Harmonic 5","Harmonic 6","Harmonic 7","Harmonic 8","Spectral Shift","Spectral Comb"},{"Tune 1","Level 1","Position 1","Wave Slot 1","Speed 1","Animate Level 1","Animate Position 1","Animation 1","Tune 2","Level 2","Position 2","Wave Slot 2","Speed 2","Animate Level 2","Animate Position 2","Animation 2","Sub Tune","Sub Level","Hard Sync 1 to 2","Sub Wave","Phase Warp 1","Position Slew 1","Phase Warp 2","Position Slew 2"}};
        static const char *const grid[]={"1/64","1/32","1/16T","1/16","1/8T","1/8","1/4T","1/8.","1/4","1/4.","1/2","1/2.","1","2","4","8"};
        static const unsigned short cy_ms134[]={10,11,11,12,12,13,14,14,15,16,17,18,19,20,21,22,23,24,26,27,29,30,32,34,35,37,39,41,44,46,49,51,54,57,60,63,67,70,74,78,82,87,91,96,101,107,113,119,125,132,139,146,154,163,172,181,191,201,212,223,235,248,261,275,290,306,323,340,358,378,398,420,442,466,492,518,546,576,607,640,674,711,749,789,832,877,924,974,1027,1083,1141,1203,1268,1336,1408,1485,1565,1649,1739,1832,1932,2036,2146,2262,2384,2513,2649,2792,2943,3102,3270,3446,3632,3829,4036,4254,4484,4726,4981,5251,5534,5834,6149,6481,6831,7201,7590,8000};
static void speed134(char *out,int n,int mode){
    if(mode>=5){const char *p=grid[n>>3];while((*out++=*p++)){}return;}
    int t=cy_ms134[n];
    if(t>=1000)*out++='0'+t/1000;
    if(t>=100)*out++='0'+(t/100)%10;
    *out++='0'+t/10%10;*out++='0'+t%10;*out=0;
}
static const char *const panel142[2][8]={
 {"TUN","16'","8'","4'","BRI","SPD","ENS","LEV"},
 {"TUN","DIV1","DIV2","OP","WAV1","WAV2","SHFT","LEV"}};
static const char *const help142[2][8]={
 {"Tune","16' Register","8' Register","4' Register","Brightness","Ensemble Speed","Ensemble","Level"},
 {"Tune","Divider 1","Divider 2","Logic Operation","Waveform 1","Waveform 2","Bit Rotation","Level"}};
static void vstext(int kind,int j,int word,char *out){
 if(kind==16){
    int n=(word>>8)&127;
    if(j){wtext(2,n,out);return;}
    int db=n<64?-((64-n)*240+32)/64:((n-64)*120+31)/63;
    if(db){*out++=db<0?'-':'+';if(db<0)db=-db;}
    if(db>=100)*out++='0'+db/100;
    *out++='0'+db/10%10;
    if(db%10){*out++='.';*out++='0'+db%10;}
    *out=0;return;
 }
 int n=(word>>8)&127;
 if(!j){wtext(8,((word*100+128)>>8)-6400,out);return;}
 if(kind==17||kind==18){
    if(kind==17||j==7){wtext(2,n,out);return;}
    if(j<=2||j==6){wtext(2,(n>>4)+(j!=6),out);return;}
    static const char *const choices[]={"XOR","AND","OR","NAND","SIN","TRI","SAW","SQR"};
    const char *p=choices[(j==3?0:4)+(n>>5)];while((*out++=*p++)){}return;
 }
 if(kind==15){
    if(j==8||j==16){
        int cents=((word*100+128)>>8)-6400;
        if(j==16&&word>16384)cents=((word-16384)*100+126)/252;
        wtext(8,cents,out);return;
    }
    if(j==3||j==11){int m=n+1;if(m>=100)*out++='1';if(m>=10)*out++='0'+(m/10)%10;*out++='0'+m%10;*out=0;return;}
    if(j==18){const char *s=n>=64?"ON":"OFF";while((*out++=*s++)){}return;}
    if(j==7||j==15||j==19||j==4||j==12){
        static const char *const anim[]={"EXPD","RMPD","TRI","RMPU","EXPU","LDN","LTRI","LSQR","LUP","RAND","S&H","WT2"};
        static const char *const wave[]={"TRI","SIN","SAW","SQR"};
        const char *p;
        if(j==19)p=wave[n>>5];
        else if(j==7||j==15)p=n>=11&&j==15?"WT1":anim[n>11?11:n];
        else {speed134(out,n,KIT_POINTER && UI_TRACK<16 ? KIT_POINTER[52+1163*UI_TRACK+20+2*(j==4?48:37)] : 0);return;}
        while((*out++=*p++)){}return;
    }
    wtext(j==5||j==6||j==13||j==14||j==20||j==22?3:2,n,out);return;
 }
 if(kind==14&&j==16){wtext(6,n,out);return;}
 if(kind==13&&j>=8&&j<12){wtext(3,40+(n*48+63)/127,out);return;}
 wtext(kind==13&&j>=4&&j<=7?12:kind==14&&(j==4||j==5)?3:2,n,out);
}
static void op_header(int j,int word,char *dst){
    if(wr_active()==15 && (opids[j]==cyids[3]||opids[j]==cyids[11])){
        int n=(word>>8)&127;
        const volatile u8 *rec=(const volatile u8 *)(0x468a0000u+72u*n);
        if(*(const volatile u32 *)rec){
            int z=0;while(z<7 && rec[20+z]){dst[z]=(char)rec[20+z];z++;}dst[z]=0;
        }else{dst[0]='-';dst[1]='-';dst[2]=0;}
        return;
    }
    if(wr_active()>=13)for(int i=0;i<(wr_active()>=17?8:wr_active()==16?2:wr_active()==15?24:wr_active()==14?18:16);i++)if((wr_active()==16?buids139:wr_active()==15?cyids:wr_active()==14?spids:drids)[i]==opids[j]){vstext(wr_active(),i,word,dst);return;}
    if(wr_active()==12)for(int i=0;i<12;i++)if(drids[i]==opids[j]){twtext(i,word,dst);return;}
    if(wr_active()>=6)for(int i=0;i<(wr_active()==6?32:wr_active()>=17?8:wr_active()==16?2:wr_active()==15?24:wr_active()==14?18:wr_active()==12?12:16);i++)if((wr_active()==6?scids:wr_active()==16?buids139:wr_active()==15?cyids:wr_active()==14?spids:drids)[i]==opids[j]){if(wr_active()>6)drtext(wr_active()==9?0:wr_active()>=10?wr_active()-7:wr_active()-6,i,word,dst);else sctext(i,word,dst);return;}
    if(wr_active()==5)for(int i=0;i<40;i++)if(czids[i]==opids[j]){cztext(i,czdecode(i,(word>>8)&127),dst);return;}
    if(wr_active()==4)for(int i=0;i<32;i++)if(chids[i]==opids[j]){int dest=KIT_POINTER && UI_TRACK<16?chdecode(28,KIT_POINTER[52+1163u*UI_TRACK+20+2*chslots[28]]):0;chtext(i,chdecode(i,(word>>8)&127),dest,dst);return;}
    
    int fixed=0;
    if(j>=8 && j<40 && (j&7)<2 && KIT_POINTER && UI_TRACK<16){
        int m=j&~7;
        int x=KIT_POINTER[52+1163u*UI_TRACK+20+2*op_param_slots[m]];
        fixed=op_decode(m,x<<8);
    }
    int v=j<40?op_decode(j,word):(word>>8)&127;
    if(j>=8 && j<40 && !(j&7))fixed=v;
    op_text(j,v,fixed,dst);
    if(j>=44 && v!=64){
        *dst++=v<64?'L':'H';*dst++='P';
        int hz=op_cut[v],n=0;char digits[5];
        do{digits[n++]='0'+hz%10;hz/=10;}while(hz);
        while(n)*dst++=digits[--n];
        *dst++='H';*dst++='z';*dst=0;
    }
    if(fixed && (j&7)==1){while(*dst)dst++;*dst++='H';*dst++='z';*dst=0;}
}
static void op_cb0(int x,char *d){op_header(0,x,d);}
static void op_cb1(int x,char *d){op_header(1,x,d);}
static void op_cb2(int x,char *d){op_header(2,x,d);}
static void op_cb3(int x,char *d){op_header(3,x,d);}
static void op_cb4(int x,char *d){op_header(4,x,d);}
static void op_cb5(int x,char *d){op_header(5,x,d);}
static void op_cb6(int x,char *d){op_header(6,x,d);}
static void op_cb7(int x,char *d){op_header(7,x,d);}
static void op_cb8(int x,char *d){op_header(8,x,d);}
static void op_cb9(int x,char *d){op_header(9,x,d);}
static void op_cb10(int x,char *d){op_header(10,x,d);}
static void op_cb11(int x,char *d){op_header(11,x,d);}
static void op_cb12(int x,char *d){op_header(12,x,d);}
static void op_cb13(int x,char *d){op_header(13,x,d);}
static void op_cb14(int x,char *d){op_header(14,x,d);}
static void op_cb15(int x,char *d){op_header(15,x,d);}
static void op_cb16(int x,char *d){op_header(16,x,d);}
static void op_cb17(int x,char *d){op_header(17,x,d);}
static void op_cb18(int x,char *d){op_header(18,x,d);}
static void op_cb19(int x,char *d){op_header(19,x,d);}
static void op_cb20(int x,char *d){op_header(20,x,d);}
static void op_cb21(int x,char *d){op_header(21,x,d);}
static void op_cb22(int x,char *d){op_header(22,x,d);}
static void op_cb23(int x,char *d){op_header(23,x,d);}
static void op_cb24(int x,char *d){op_header(24,x,d);}
static void op_cb25(int x,char *d){op_header(25,x,d);}
static void op_cb26(int x,char *d){op_header(26,x,d);}
static void op_cb27(int x,char *d){op_header(27,x,d);}
static void op_cb28(int x,char *d){op_header(28,x,d);}
static void op_cb29(int x,char *d){op_header(29,x,d);}
static void op_cb30(int x,char *d){op_header(30,x,d);}
static void op_cb31(int x,char *d){op_header(31,x,d);}
static void op_cb32(int x,char *d){op_header(32,x,d);}
static void op_cb33(int x,char *d){op_header(33,x,d);}
static void op_cb34(int x,char *d){op_header(34,x,d);}
static void op_cb35(int x,char *d){op_header(35,x,d);}
static void op_cb36(int x,char *d){op_header(36,x,d);}
static void op_cb37(int x,char *d){op_header(37,x,d);}
static void op_cb38(int x,char *d){op_header(38,x,d);}
static void op_cb39(int x,char *d){op_header(39,x,d);}
static void op_cb40(int x,char *d){op_header(40,x,d);}
static void op_cb41(int x,char *d){op_header(41,x,d);}
static void op_cb42(int x,char *d){op_header(42,x,d);}
static void op_cb43(int x,char *d){op_header(43,x,d);}
static void op_cb44(int x,char *d){op_header(44,x,d);}
static void op_cb45(int x,char *d){op_header(45,x,d);}
static void op_cb46(int x,char *d){op_header(46,x,d);}
static void op_cb47(int x,char *d){op_header(47,x,d);}
static void (*const op_cb[])(int,char*)={op_cb0,op_cb1,op_cb2,op_cb3,op_cb4,op_cb5,op_cb6,op_cb7,op_cb8,op_cb9,op_cb10,op_cb11,op_cb12,op_cb13,op_cb14,op_cb15,op_cb16,op_cb17,op_cb18,op_cb19,op_cb20,op_cb21,op_cb22,op_cb23,op_cb24,op_cb25,op_cb26,op_cb27,op_cb28,op_cb29,op_cb30,op_cb31,op_cb32,op_cb33,op_cb34,op_cb35,op_cb36,op_cb37,op_cb38,op_cb39,op_cb40,op_cb41,op_cb42,op_cb43,op_cb44,op_cb45,op_cb46,op_cb47};
#define OP_TYPE(i) ((u32 *)(0x4243325cu+68u*(i)+4))
static void op_formats(int enable){
    static u32 limits140[3] __attribute__((section(".data")))= {0};
    for(int i=0;i<3;i++){
        u32 *r=(u32*)RECORD(i==0?247:i==1?248:261);
        if(enable){
            limits140[i]=r[3];
            if(wr_active()==15)r[3]=i?2816:32512;
        }else r[3]=limits140[i];
    }
    /* SHFT uses the reset-to-centre lane. Keep the stock bounds for other engines. */
    static u32 bounds141[2] __attribute__((section(".data")))={0};
    u32 *shft141=(u32*)RECORD(238);
    if(enable){
        bounds141[0]=shft141[2];bounds141[1]=shft141[3];
        if(wr_active()==14){shft141[2]=0;shft141[3]=32512;}
    }else{shft141[2]=bounds141[0];shft141[3]=bounds141[1];}
    /* Slot 46 doubles as WAVETONE TYPE. Restore its actual range on exit. */
    static u32 saved_limit __attribute__((section(".data")))=0;
    u32 *record=(u32 *)RECORD(czids[7]);
    if(enable){
        saved_limit=record[3];
        if(wr_active()==5)record[3]=0x7f00;
    }else record[3]=saved_limit;
    static u32 save[48][6] __attribute__((section(".data")))={{0}};
    for(int j=0;j<48;j++){
        u32 id=opids[j],*r=(u32 *)RECORD(id),*t=OP_TYPE(id);
        if(enable){
            save[j][0]=r[13]; save[j][1]=r[5];
            r[13]=(u32)op_cb[j];
            for(int k=0;k<4;k++)save[j][2+k]=t[k];
            /* Use an ordinary coarse encoder type, not a 1/256 pitch or FM ratio knob. */
            if(r[5]){
                r[5]=0;
                for(int k=0;k<4;k++)t[k]=OP_TYPE(252)[k];
            }
        }else{
            r[13]=save[j][0];r[5]=save[j][1];
            for(int k=0;k<4;k++)t[k]=save[j][2+k];
        }
    }
}
/* Sort only the final destination vector. Keep the actual IDs when selecting a row. */
void op_sort(u32 **v){
    int wave=wr_active()>=3,n=wr_active()>=17?8:wr_active()==16?2:wr_active()==15?24:wr_active()==14?18:wr_active()==12?12:wr_active()==6?32:wr_active()>6?16:wave&&wr_active()!=5?32:40;
    const unsigned short *ids=wr_active()==16?buids139:wr_active()==15?cyids:wr_active()==14?spids:wr_active()>6?drids:wr_active()==6?scids:wr_active()==5?czids:wr_active()==4?chids:opui;
    if((!wave && wr_active()!=2) || !v || !v[0] || v[1]<v[0] || v[1]-v[0]>101)return;
    u32 *at[40];int count=0;
    for(u32 *p=v[0];p<v[1];p++){
        for(int j=0;j<n;j++)if(*p==ids[j]){
            if(count==n)return;
            at[count++]=p;break;
        }
    }
    if(count==n)for(int j=0;j<n;j++)*at[j]=ids[j];
}
u32 op_group(u32 rec){
    if(wr_active()>=6)for(int j=0;j<(wr_active()==6?32:wr_active()>=17?8:wr_active()==16?2:wr_active()==15?24:wr_active()==14?18:wr_active()==12?12:16);j++)if(rec==(wr_active()==6?scids:wr_active()==16?buids139:wr_active()==15?cyids:wr_active()==14?spids:drids)[j])return 1;
    if(wr_active()==5)for(int j=0;j<40;j++)if(rec==czids[j])return 1;
    if(wr_active()==4)for(int j=0;j<32;j++)if(rec==chids[j])return 1;
    if(wr_active()==2)for(int j=0;j<40;j++)if(rec==opids[j])return 1;
    return ((u32 (*)(u32))0x400dbce8)(rec);
}

static int names_on __attribute__((section(".data"))) = -1;

static void wr_names(void)
{
    int on = wr_active();
    int key = on;   /* PERC: one set of names a machine */
    const char *mode_name=0,*mode_long=0;
    int mode_idx=on==8?13:5;
    int pi=0;
    if(on==7||on==8||on==9){
        u8 t=UI_TRACK;
        unsigned char *kit=KIT_POINTER;
        int type=(kit && t<16)?(kit[52u+1163u*t+20u+2u*35u]&127):0;
        pi=(type*3+63)/127;
        if(pi)pi--;
        if(on==9){
            mode_name=perc_f[pi];mode_long=perc_fl[pi];
            if(key==names_on && NAME_SHORT(drids[14])!=perc_g[pi]){
                NAME_LONG(drids[14])=perc_gl[pi];
                NAME_SHORT(drids[14])=perc_g[pi];
            }
        }else{
        mode_name=(on==8?metal_f:snare_f)[(type*3+63)/127];
        mode_long=(on==8?metal_long:snare_long)[(type*3+63)/127];
        }
        if(key==names_on && NAME_SHORT(drids[mode_idx])!=mode_name){
            NAME_LONG(drids[mode_idx])=mode_long;
            NAME_SHORT(drids[mode_idx])=mode_name;
        }
    }
    if (key == names_on)
        return;
    extern void smp_formats(int kind);
    static const char *save[96] __attribute__((section(".data")))={0};
    if(names_on>=2&&names_on<=18)op_formats(0);
    if(names_on>=2&&names_on<=18)for(int j=0;j<48;j++){
        NAME_LONG(opids[j])=save[j]; NAME_SHORT(opids[j])=save[48+j];
    }
                            /* v0.15: the sample machines' value text */
    if(on>=2&&on<=18)op_formats(1);
    if(on>=2&&on<=18)for(int j=0;j<48;j++){
        save[j]=NAME_LONG(opids[j]);save[48+j]=NAME_SHORT(opids[j]);
        NAME_LONG(opids[j])=oplong[j];NAME_SHORT(opids[j])=oplabel[j];
    }
    if(on==17||on==18){
        for(int j=0;j<8;j++){
            NAME_LONG(drids[j])=help142[on-17][j];NAME_SHORT(drids[j])=panel142[on-17][j];
        }
    }
    if(on==16){
        NAME_LONG(252)="Input Gain (dB)";NAME_LONG(256)="Stereo Width";
        NAME_SHORT(252)="GAIN";NAME_SHORT(256)="WID";
    }
    if(on>=4 && on<=15){
        int d=on==9?0:on>=10?on-7:on-6;
        int n=on==15?24:on==14?18:on==12?12:on==5?40:on>=7?16:32;
        const unsigned short *ids=on==4?chids:on==5?czids:on==6?scids:on==15?cyids:on==14?spids:drids;
        const char *const *full=on>=13?vs_long[on-13]:on==12?twfull:on==4?chlong:on==5?czlong:on==6?sclong:drlong+16*d;
        const char *const *shorts=on>=13?vs_short[on-13]:on==12?twshort:on==4?chlabels:on==5?czlabels:on==6?sclabels:drlabels[d];
        for(int j=0;j<n;j++){
            NAME_LONG(ids[j])=full[j];
            NAME_SHORT(ids[j])=shorts[j];
        }
    }
    if(on==9){NAME_LONG(drids[14])=perc_gl[pi];NAME_SHORT(drids[14])=perc_g[pi];}
    if(mode_name){
        NAME_LONG(drids[mode_idx])=mode_long;
        NAME_SHORT(drids[mode_idx])=mode_name;
    }
    names_on = key;
}

/* v0.22: the UI loop's draw of its screen (0x4011d32a(screen, canvas), at 0x4002e4ca),
 * then, while it is up, the RECORDER over all of it (rec.c, smp_page.c) */
#define SCREEN_DRAW ((void (*)(void *, void *))0x4011D32Au)
void *wr_screen_obj __attribute__((section(".data"), aligned(4))) = 0;   /* v0.30: its views (rec.c) */
u32 wr_draws __attribute__((section(".data"), aligned(4))) = 0;   /* v0.40: the screen's draws (smp_page.c) */
/* UI-only words in the second half of the reserved 128-byte meter mailbox.
   Written and read on the display task. Audio publishes level[] as before. */
typedef struct {u32 shown,source,height,at,stamp,deadline,peak;} FDisplay137;
#define FD137 ((volatile FDisplay137 *)0x4689f040u)
#define T137 (*(volatile u32*)0x4058e8d4u)
static inline u32 bars137(u32 v){
    /* Piecewise display scale. Preserve low-level activity without floating point. */
    return v>=16384?7+((v-16384)>>13):v>=4096?4+((v-4096)>>12):
           v>=512?2+((v-512)>>11):v>=64;
}
static int follow_dirty137(void){
    volatile FDisplay137 *m=FD137;
    if(!m->shown)return 0;
    unsigned src=m->source-1;
    if(src>=16){
        if(src>=32)return 0;
        volatile u32 *x=(volatile u32 *)0x4689f000u;
        u32 now=T137;
        if(x[0]!=m->stamp){m->deadline=now;m->stamp=x[0];}
        if(now-m->at<60u)return 0;
        unsigned q=x[28]==src-16 && now-m->deadline<112u ? x[30]:0;
        if(q>15)q=0;
        if(q!=m->height){m->peak=q;return 1;}
        m->at=now;
        return 0;
    }
    u32 now=T137,stamp=*(volatile u32*)0x4689f000u;
    if(stamp!=m->stamp){m->stamp=stamp;m->deadline=now;}
    u32 z=now-m->deadline>=75u?0u:((volatile unsigned short *)0x4689f008u)[src];
    if(z>m->peak)m->peak=z;
    if(now-m->at<75u)return 0;
    if(bars137(m->peak)!=m->height){m->shown=0;return 1;}
    m->at=now;m->peak=0;return 0;
}
/* Screen state only. Periods and trigger stamps use the OS 1.5 kHz clock. */
#define DATA134 __attribute__((section(".data")))
volatile u32 cy_watch134 DATA134=0,cy_hit134 DATA134=0;
static u32 cy_drawn134 DATA134=0,cy_seen134 DATA134=0;
static int cy_painted134 DATA134=0;
static int cy_moving134 DATA134=0;
static int cy_title134 DATA134=0;
static void banner134(void *c);
static int cy_dirty134(void){
    extern u32 smp_knob_at;
    if(cy_title134&&FRAMES_NOW-smp_knob_at>=1500u){cy_title134=0;return 1;}
    if(follow_dirty137())return 1;
    if(!cy_watch134)return 0;
    if(!cy_moving134 && cy_hit134==cy_seen134)return 0;
    if(FRAMES_NOW-cy_drawn134<PH_REDRAW)return 0;
    cy_moving134=0;
    return 1;
}

void wr_screen(void *screen, void *canvas)
{
    wr_screen_obj = screen;
    wr_draws++;
    extern int rec_visible(void);
    extern void rec_screen_draw(void *canvas);
    extern int slc_visible(void);
    extern void slc_draw(void *canvas);
    extern int smp_fb_visible(void);
    extern void smp_fb_draw(void *canvas, int samp);
    extern int smp_samp_of(int track);
    extern unsigned int smp_samp_word(int track);
    extern int smp_list_visible(void);
    extern void smp_list_draw(void *canvas);
    extern void sl_screen(int phase, int covered);      /* parameter slides (csrc/slides) */
    sl_screen(0, 0);
    cy_painted134=0;cy_title134=0;FD137->shown=0;
    extern u32 group138_view;group138_view=0;SCREEN_DRAW(screen, canvas);
    if(!cy_painted134)cy_watch134=0;
    extern int smp_question_up(void);
    /* v0.54: the stock NAME screen: nothing of ours over it. v0.79: nor over any stock dialog --
     * a question, a progress or a message (SAVING, ERROR, a confirm): ours come back once it closes */
    if (smp_question_up()) {
        sl_screen(1, 1);
        return;
    }
    sl_screen(1, 0);
    if(cy_title134)banner134(canvas);
    /* v0.80: stock's pop-up strip (KB Octave, a parameter's "Name=value", ...) again over our page.
     * Stock draws it as part of the screen (its view, vtable 0x402004d8, draw slot 4 = 0x400f854a:
     * the strip at the bottom, sliding in over 9 frames, only while its counter is above 0); our
     * page, drawn after stock's, covered it. The same call on the same view: the same pixels, the
     * same timing, and nothing drawn when no pop-up is up */
    extern u32 smp_view_of(u32 want);
    u32 popv = smp_view_of(0x402004D8u);
    if (popv)
        ((void (*)(void *, void *))0x400F854Au)((void *)popv, canvas);
    extern int gr_visible(void);                /* v0.69: the guardrail's message, over everything */
    extern void gr_draw(void *canvas);
    if (gr_visible())
        gr_draw(canvas);
}

/* the UI loop's redraw test, as stock (and the names kept current, once a loop; and
 * v0.15: the sample link's +Drive copy loaded once the device is up) */
extern void smp_boot(void);

static int name_tick112(void);
int wr_poll(void *screen)
{
    extern void rec_poll(void);
    extern int rec_visible(void);
    extern void jmp_poll(void);
    extern void smp_er_poll(void);
    jmp_poll();                                 /* DIRECT JUMP's setting, read and written (csrc/jump) */
    rec_poll();
    wr_names();
    extern int gr_visible(void),smp_overlay_dirty;
    (void)gr_visible();
    extern void live79_poll(void *);
    live79_poll(screen);
    static u32 shown __attribute__((section(".data")))=0;
    u32 n=*(volatile u32 *)0x46872fe4u;
    if(name_tick112()&&wr_active()==12)smp_overlay_dirty=1;
    if(shown!=n){shown=n;if(wr_active()==12||wr_active()==15)smp_overlay_dirty=1;}
    if(cy_dirty134())smp_overlay_dirty=1;
    if(smp_overlay_dirty){smp_overlay_dirty=0;SET_DIRTY(screen);}
    return IS_DIRTY(screen);
}

static void *method(void *obj, int offset)
{
    return *(void **)(*(char **)obj + offset);
}

static void px(void *c, int x, int y)
{
    SET_PIXEL(c, x, y, 1);
}

static void column(void *c, int x, int y0, int y1)
{
    if (y0 > y1) {
        int t = y0; y0 = y1; y1 = t;
    }
    for (int y = y0; y <= y1; y++)
        px(c, x, y);
}

/* A control's value under its label: a dotted track with the value filled in,
 * from the left, or from the centre for a control whose default is the middle
 * of its range (TUNE). A control of a few steps (TBL: 0..0x100) is drawn as
 * that many segments with the current one filled. */
static void indicator(void *c, int cx, int y, u32 id, int v)
{
    const int *r = RECORD(id);
    int lo = r[2], hi = r[3], def = r[4], span = hi - lo;
    if (span <= 0)
        return;
    if (v < lo) v = lo;
    if (v > hi) v = hi;
    int x0 = cx - BAR_HALF, x1 = cx + BAR_HALF;

    if (span % 0x100 == 0 && span / 0x100 < 8) {
        int n = span / 0x100 + 1, at = (v - lo) / 0x100;
        int w = (x1 - x0 + 2) / n;
        for (int k = 0; k < n; k++) {
            int a = x0 + k * w, b = a + w - 2;
            for (int x = a; x <= b; x++) {
                px(c, x, y);
                if (k == at)
                    px(c, x, y + 1);
            }
        }
        return;
    }

    for (int x = x0; x <= x1; x += 2)
        px(c, x, y);
    int at = x0 + (v - lo) * (x1 - x0) / span;
    int from = (2 * def == lo + hi) ? cx : x0;
    column(c, at, y, y + 1);
    for (int x = (from < at ? from : at); x <= (from < at ? at : from); x++)
        px(c, x, y + 1);
}

/* PERC's picture: the machine TYPE selects, its name and what it is, in the middle,
 * with its place among the machines as a row of dots under them */
static void perc_picture(void *c, void *view)
{
    u8 flag;
    int k = perc_of(GET_VALUE(view, PERC_TYPE_ID, &flag));
    TEXT(c, FONT, WAVE_X + WR_WIDTH / 2, 30, CENTRED, "%.6s", perc_machine[k]);
    TEXT(c, FONT, WAVE_X + WR_WIDTH / 2, 20, CENTRED, "%.11s", perc_what[k]);
    for (int j = 0; j < PERC_N; j++) {
        int x = WAVE_X + 12 + j * 3;
        px(c, x, 15);
        if (j == k) {
            px(c, x, 16);
            px(c, x + 1, 15);
            px(c, x + 1, 16);
        }
    }
}

/* v0.26: the Monomachine's machines (types 6, 7: docs/mnm.md), each one page of its eight
 * parameters on PERC's eight records. A parameter's knob (0..127) as the DSP reads it
 * (dnfw.perc.program: p = clamp((value >> 8) - lo, 0, top) / top, knob = p x 127, rounded);
 * an enumerated one shows its choice by name, as the Monomachine's screen does. */
static int mnm_knob(void *view, int j)
{
    u8 flag;
    int v = (GET_VALUE(view, perc_param_ids[j], &flag) >> 8) - mnm_lo[j];
    int top = mnm_top[j];
    v = v < 0 ? 0 : v > top ? top : v;
    return (v * 127 * 2 + top) / (2 * top);
}

static const char *mnm_text(void *view, int m, int j)
{
    static char num[6] __attribute__((section(".data")));
    int n = mnm_choices[m][j];
    if (!n)
        return 0;                                   /* a knob */
    int k = mnm_knob(view, j);
    if (mnm_cont(n))                                /* v0.60: DYN's 1FRQ / 2FRQ: x.x / x.xx */
        return mnm_cont_text(n, k, num);
    if (n == MNM_PCH || n == MNM_FLIST)             /* DENS's PCH2..4, FM+'s listed: the ROM's tables */
        return mnm_choice_names[mnm_choice_at[m][j] + mnm_choice(n, k)];
    int c = (k * n) >> 7;
    if (n == MNM_WAVES || n == 2 * MNM_WAVES) {     /* the ROM waves: S01..S32 (DDRW, DENS: the */
        c &= MNM_WAVES - 1;                         /* Digibank's 64, here the 32 twice) */
        num[0] = 'S'; num[1] = '0' + (c + 1) / 10; num[2] = '0' + (c + 1) % 10; num[3] = 0;
        return num;
    }
    return mnm_choice_names[mnm_choice_at[m][j] + c];
}

/* The sample machines (docs/sampler.md). A control's 0..top value, as the DSP reads it
 * (dnfw.sampler.program.ctl). */
static int smp_get(void *view, u32 id)
{
    u8 flag;
    int v = GET_VALUE(view, id, &flag) >> 8;
    const int *r = RECORD(id);
    int lo = r[2] >> 8, top = (r[3] >> 8) - lo;
    v -= lo;
    return v < 0 ? 0 : v > top ? top : v;
}

/* v0.48: STRT, LEN, LOOP's place across W from the whole word, 0..120.00 (dnfw.sampler.program.ctl_pos) */
static int smp_pos(void *view, u32 id, int w)
{
    u8 flag;
    int v = GET_VALUE(view, id, &flag);
    v = v < 0 ? 0 : v > 0x7800 ? 0x7800 : v;
    return v * w / 0x7800;
}

/* the pool's names: the sample link's (csrc/sampler/link.c) once a pool has been sent,
 * the built-in test sounds until then; 0 for a slot the pool does not hold (K from 1) */
extern int smp_count(void);
extern const char *smp_name(int k);

extern int smp_view_bank(void *view), smp_bank_count(int b);
static const char *sound_name(void *view, int k)  /* v0.65: in SAMP's bank */
{
    int b = smp_view_bank(view);
    int n = b ? smp_bank_count(b) : smp_count();
    if (n >= 0)
        return k <= n && k <= 127 ? smp_name(b * 128 + k - 1) : 0;
    return k <= SMP_SOUNDS ? smp_sound[k - 1] : 0;
}

static const char *smp_text(void *view, u32 id, int kind, const char *label)
{
    static char buf[6] __attribute__((section(".data")));
    if (id == SMP_PLAY_ID) {
        int k = smp_get(view, id) * 4 / 128;
        return smp_play[k > 3 ? 3 : k];
    }
    if (id == SMP_SAMP_ID) {
        int k = smp_get(view, id);
        if (k == 0)
            return "OFF";
        const char *nm = sound_name(view, k);
        if (nm && nm[0])
            return nm;
        buf[0] = '0' + k / 100; buf[1] = '0' + k / 10 % 10; buf[2] = '0' + k % 10; buf[3] = 0;
        return buf[0] == '0' ? buf + 1 : buf;
    }
    if (id == SMP_BARS_ID) {                    /* the DSP's index: the thresholds it compares */
        int v = smp_get(view, id), k = 0;
        while (k < 7 && v >= smp_bars_steps[k])
            k++;
        return smp_bars[k];
    }
    if (id == SMP_SEG_ID) {                     /* a segment, 1/n of a bar: 32 >> index (v0.18) */
        int v = smp_get(view, id), k = 0;
        while (k < 7 && v >= smp_seg_steps[k])
            k++;
        int n = 32 >> k;
        buf[0] = 'S';
        if (n >= 100) { buf[1] = '1'; buf[2] = '2'; buf[3] = '8'; buf[4] = 0; }
        else if (n >= 10) { buf[1] = '0' + n / 10; buf[2] = '0' + n % 10; buf[3] = 0; }
        else { buf[1] = '0' + n; buf[2] = 0; }
        return buf;
    }
    if (id == SMP_MODE_ID) {
        int k = smp_get(view, id) * 4 / 128;
        return smp_play[k > 3 ? 3 : k];
    }
    if (kind == SMP_GRID_KIND && id == SMP_GRID_ID) {
        int g = smp_get(view, id) / 24;
        int n = smp_grids[g > 4 ? 4 : g];
        buf[0] = 'G'; buf[1] = '0' + n / 10; buf[2] = '0' + n % 10; buf[3] = 0;
        if (n < 10) { buf[1] = '0' + n; buf[2] = 0; }
        return buf;
    }
    return label;
}

/* the picture: the machine and the sound in the middle; under them the sample as a bar,
 * the part that plays solid (STRT..STRT+LEN, or GRID's slice) and LOOP's point marked */
static void smp_picture(void *c, void *view, int kind)
{
    int k = smp_get(view, SMP_SAMP_ID);
    const char *snd = k == 0 ? "OFF" : sound_name(view, k);
    if (!snd)
        snd = "EMPTY";
    TEXT(c, FONT, WAVE_X + WR_WIDTH / 2, 30, CENTRED, "%.7s", smp_machine[SMP_IDX(kind)]);
    TEXT(c, FONT, WAVE_X + WR_WIDTH / 2, 21, CENTRED, "%.5s", snd);
    int w = WR_WIDTH - 8, x0 = WAVE_X + 4, a, b, loop = -1;
    if (kind == SMP_GRID_KIND) {
        int g = smp_get(view, SMP_GRID_ID) / 24, n = smp_grids[g > 4 ? 4 : g];
        int s = (smp_get(view, SMP_SLICE_ID) >> 1) & (n - 1);
        int len = (smp_get(view, SMP_SLEN_ID) >> 1) + 1;
        a = s * w / n;
        b = (s + len) * w / n;
        for (int j = 0; j <= n && n <= 32; j++)
            px(c, x0 + j * w / n, POS_Y + 2);
    } else if (kind == SMP_WERP_KIND) {         /* the whole sample, its segments ticked */
        int v = smp_get(view, SMP_SEG_ID), j = 0;
        while (j < 7 && v >= smp_seg_steps[j])
            j++;
        int n = 32 >> j;                        /* (per bar; the ticks are drawn up to 32) */
        a = 0;
        b = w;
        for (int i = 0; i <= n && n <= 32; i++)
            px(c, x0 + i * w / n, POS_Y + 2);
    } else {
        a = smp_pos(view, SMP_STRT_ID, w);     /* v0.48: the fine word (fmt.c smp_fine) */
        b = a + smp_pos(view, SMP_LEN_ID, w);
        loop = smp_pos(view, SMP_LOOP_ID, w);
    }
    if (b > w) b = w;
    for (int x = 0; x <= w; x += 2)
        px(c, x0 + x, POS_Y);
    for (int x = a; x <= b; x++) {
        px(c, x0 + x, POS_Y);
        px(c, x0 + x, POS_Y + 1);
    }
    if (loop >= 0) {
        int pmode = smp_get(view, SMP_PLAY_ID) * 4 / 128;
        if (pmode == 1 || pmode == 2)               /* REVL, FWDL: the loop point */
            column(c, x0 + loop, POS_Y - 2, POS_Y + 3);
    }
}

/* Every cell widget of a stock page is drawn by 0x4006448a(view, canvas, x, y, id, ...),
 * and as each one finishes (wr_cell_tail) this is told which: parameter slides draw their
 * marks there. (Until v0.44 it also drew PING's TYPE cell as a name; v0.45: PING removed.) */
void wr_cell(void *view, void *canvas, int x0, int y0, u32 id)
{
    extern void sl_cell(void *view, void *canvas, int x, int y, u32 id);
    sl_cell(view, canvas, x0, y0, id);          /* parameter slides: SLD/SLEN on TRIG page 2 */
}

#define OP_LABEL(c,x,y,v) ((void (*)(void *,u32,int,int,int,int,const char *,const char *,...))0x40115668u)(c,0x40291760u,x,y,1,0,0,"%s",v)
static void op_line(void *c,int x,int y,int X,int Y){
    int dx=X-x,dy=Y-y;
    int a=dx<0?-dx:dx,b=dy<0?-dy:dy,n=a>b?a:b;
    if(!n){px(c,x,y);return;}
    for(int k=0;k<=n;k++)px(c,x+k*dx/n,y+k*dy/n);
}
/* Centres are 22 pixels apart. Each icon owns 17 x 11 pixels. */
static void op_wave_icon(void *c,int x,int y,int wave){
    static const signed char points[10][17]={
        {0,2,4,5,5,5,4,2,0,-2,-4,-5,-5,-5,-4,-2,0},
        {-5,-4,-3,-1,0,1,3,4,5,4,3,1,0,-1,-3,-4,-5},
        {-5,-4,-4,-3,-2,-2,-1,0,0,1,2,2,3,4,4,5,-5},
        {5,5,5,5,5,5,5,5,-5,-5,-5,-5,-5,-5,-5,-5,5},
        {0,2,4,5,5,5,4,2,0,0,0,0,0,0,0,0,0},
        {0,2,4,5,5,5,4,2,0,2,4,5,5,5,4,2,0},
        {5,5,5,5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,5},
        {5,5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,-5,5},
        {0,-4,4,-2,1,-5,3,-1,5,0,-3,3,-5,1,-2,4,0},
        {0,2,1,4,5,2,3,-1,-4,-2,-5,-3,1,0,3,2,0}
    };
    const signed char *w=points[wave>9?9:wave];
    for(int k=1;k<=16;k++)op_line(c,x-9+k,y+w[k-1],x-8+k,y+w[k]);
}
/* Native 1.11 SYN grid. Like FLTR: origin of the bitmap is 7 px above
   the caption. Only decoded values reach the stock sprite lookup. */
extern int smp_values_held(void),smp_knob_code;
extern u32 smp_knob_at;
static int show25(int i){
    return smp_values_held()||(smp_knob_code==i+1 &&
        *(volatile u32 *)0x4058e8d4u-smp_knob_at<1500u);
}
static void label25(void *c,int x,int y,const char *s){
    int n=0;
    while(s[n]&&n<7)n++;
    if(n<=4){OP_LABEL(c,x,y,s);return;}
    ((void (*)(void *,u32,int,int,int,int,const char *,const char *,...))0x40115668u)
        (c,0x40293c64u,x,y,1,0,0,"%s",s);
}
static void bitmap25(void *c,u32 art,int x,int y){
    ((void(*)(void *,u32,int,int,int))0x401157fc)(c,art,x,y,0);
}
static void dial25(void *c,int x,int y,int v,int bipolar){
    if(v<0)v=0;
    if(v>127)v=127;
    if(bipolar){
        ((void(*)(int,int,void *,int,int))0x400bd206)(0,v<<8,c,x,y);
    }else{
        u32 img=((u32(*)(u32,int,int))0x40115ca8)(0x4464580c,12+(v*72+63)/127,0);
        bitmap25(c,img,x,y);
    }
}
static void switch25(void *c,int x,int y,int v){
    ((void(*)(int,int,void *,int,int))0x400bc414)(0,!!v<<8,c,x,y);
}
/* Wavetone RSET outline with a detent for each decoded state. */
static void selector44(void *c,int x,int y,int v,int top,const char *s){
    int d=x-5+(10*v+top/2)/top;
    label25(c,x,y+10,s);
    for(int k=-2;k<=2;k++){
        int w=k==2||k==-2?1:2;
        op_line(c,d-w,y+4+k,d+w,y+4+k);
        for(int dir=-1;dir<=1;dir+=2){
            int edge=x+dir*8;
            if(w==1){
                int end=x+dir*7;
                if((end-d)*dir>2)op_line(c,end,y+4+k,d+dir*3,y+4+k);
            }else if((edge-d)*dir>2)px(c,edge,y+4+k);
        }
    }
}
/* FM Tone ratio frame, with an operator letter in the top border. */
static void ratio44(void *c,int x,int y,int op,const char *s){
    label25(c,x,y+6,s);
    op_line(c,x-10,y,x+10,y);
    for(int dir=-1;dir<=1;dir+=2){
        int edge=x+11*dir;
        op_line(c,edge,y+1,edge,y+15);
        op_line(c,edge-dir,y+16,x+(op?4*dir:0),y+16);
    }
    if(op){
        char name[2]={'A'+op-1,0};
        label25(c,x,y+14,name);
    }
}
static void invert25(void *c,int x,int y,int h){
    if(!c)return;
    u32 *a=c,*p=(u32 *)a[4];
    if(!p||a[1]!=128||a[2]<(unsigned)(y+h)||a[3]<2)return;
    for(int k=x-11;k<=x+11;k++)
        for(int z=y;z<y+h;z++)p[k*a[3]+(z>>5)]^=0x80000000u>>(z&31);
}
static void point25(void *c,int x,int y){
    for(int k=-1;k<=1;k++){
        px(c,x+k,y-1);px(c,x+k,y+1);px(c,x-1,y+k);px(c,x+1,y+k);
    }
}
void trx_cell25(void *c,int i,const char *label,int v,const char *type,int locked){
    int x=24+26*(i&3),y=i<4?27:0;
    if(!label){bitmap25(c,0x446452a8,x+1,y+7);return;}
    char num[4],*p=num;
    if(v>=100)*p++='1';
    if(v>=10)*p++='0'+v/10%10;
    *p++='0'+v%10;*p=0;
    extern int smp_func_held,smp_dsp_load(void),smp_skipped_any(void);
    char cpu[6];
    if(!i&&smp_func_held){
        int load=smp_dsp_load();
        if(smp_skipped_any())label="SKIP";
        else if(load<0)label="CPU";
        else{
            if(load>999)load=999;
            char *q=cpu;
            if(load>=100)*q++='0'+load/100;
            if(load>=10)*q++='0'+load/10%10;
            *q++='0'+load%10;*q++='%';*q=0;
            label=cpu;
        }
    }
    label25(c,x+9,y,show25(i)&&!type?num:label);
    if(type){
        OP_LABEL(c,x+9,y+17,"TRX");OP_LABEL(c,x+9,y+9,type);
    }else dial25(c,x,y+7,v,0);
    if(locked)invert25(c,x+9,y,26);
}
/* D C B A. Direct modulators run across the centre, bypasses above,
   carriers feed the output rail below. */
static void route25(void *c,int alg,int fbo,int fbk){
    for(int i=0;i<4;i++){
        int x=111-26*i;
        char s[2]={'A'+i,0};
        OP_LABEL(c,x,40,s);
        for(int k=-5;k<=5;k++){
            px(c,x+k,38);px(c,x+k,46);
            if(k>=-4&&k<=4){px(c,x-5,42+k);px(c,x+5,42+k);}
        }
        if(i==fbo){
            /* The corner badge stays visible when feedback is off. */
            for(int k=0;k<5;k++){
                px(c,x+5+k,44);px(c,x+5+k,48);
                px(c,x+5,44+k);px(c,x+9,44+k);
            }
            if(fbk){
                u32 *a=c,*p=(u32 *)a[4];
                if(p&&a[1]==128&&a[2]>=47&&a[3]>=2)
                    for(int col=x-4;col<=x+4;col++)
                        p[col*a[3]+1]^=0x01fc0000u; /* y=39..45 */
            }
        }
        if(op_routes[alg][4]&(1<<i)){
            op_line(c,x,37,x,35);op_line(c,x,35,122,35);
        }
        for(int j=i+1;j<4;j++)if(op_routes[alg][i]&(1<<j)){
            int b=111-26*j;
            if(j==i+1){
                op_line(c,b+6,42,x-6,42);px(c,x-7,41);px(c,x-7,43);
            }else{
                int h=49+((j-i==3||i==1)?3:0);
                op_line(c,b,47,b,h);op_line(c,b,h,x,h);op_line(c,x,h,x,47);
                px(c,x-1,48);px(c,x+1,48);
            }
        }
    }
    px(c,121,34);px(c,121,36);
}
/* OP-4 has delay and a held endpoint, no release leg. */
static void ade25(void *c,int *v){
    int a=22+(v[4]*14+63)/127,b=a+3+(v[5]*25+63)/127;
    int d=b+3+(v[6]*49+63)/127,e=8+(v[7]*15+63)/127;
    for(int y=8;y<=23;y+=3){
        if(v[4])px(c,a,y);
        px(c,b,y);if(y<e)px(c,d,y);
    }
    op_line(c,21,8,a,8);op_line(c,a,8,b,23);
    /* Straight display segments only. DSP decay remains exponential. */
    op_line(c,b,23,d,e);
    op_line(c,d,e,123,e);
    if(v[4])point25(c,a,8);
    point25(c,b,23);point25(c,d,e);
}
static int w_abs(int a){return a<0?-a:a;}
static int w_sin(int x){
    x=(x+4096)&255;
    int a=x&127, v=a*(128-a)/64;
    return x>=128?-v:v;
}
static int plot25(int y){return y<18?11:y>34?41:11+((y-18)*30+8)/16;}
#define px(c,x,y) px(c,(x)-3,plot25(y))
#define op_line(c,x,y,X,Y) op_line(c,(x)-3,plot25(y),(X)-3,plot25(Y))
static void w_plot(void *c,int page,const int *v){
    if(!page){
        /* Approximate spectral weights in fixed point. */
        static const unsigned short ctr[]={32,41,53,68,88,114,147,189,240};
        int j=v[1]/16,mid=ctr[j]+(ctr[j+1]-ctr[j])*(v[1]%16)/16;
        int width=5+v[2]*v[2]*136/16129;
        int cut=27+v[6]*v[6]*157/16129;
        int segment=v[0]/18;if(segment>6)segment=6;
        int offset=v[0]-wsteps[segment],span=wsteps[segment+1]-wsteps[segment];
        int weights[16],peak=1;
        for(int h=2;h<=15;h++){
            int d=16*h-mid, q=width*width;
            if(v[2]>82)d=d*(127-v[2])/45;
            int a=2048*q/(q+d*d);
            a=a*a/2048;
            int tilt=200+(h-5)*(v[3]-64);
            if(tilt<18)tilt=18;
            a=a*tilt/200*tilt/200;
            a=a*(h%2?v[4]:128-v[4])/64;
            if(h%3!=1)a=a*(127-v[5])/127;
            int z=16*h*64/cut;if(v[6]>108)z=z*(127-v[6])/19;int z2=z*z/64;
            a=a*4096/(4096+z2*z2);
            int k=16*segment+h;
            int level=(wcurves[k]*(span-offset)+wcurves[k+16]*offset)/span;
            weights[h]=a*level/64;
            if(weights[h]>peak)peak=weights[h];
        }
        for(int h=1;h<=15;h++){
            int a=h==1?v[7]*2:weights[h]*(127-v[7])/peak;
            int x=27+(h-1)*47/7,y=18+16*a/(a+36);
            for(int k=0;k<4;k++)op_line(c,x+k,18,x+k,y);
        }
        return;
    }
    int last=26;
    for(int k=0;k<=97;k++){
        int x=k*256/97,z=0;
        if(page==1){
            /* One detuned OSC2 period. The level shows its share of the mix. */
            x=(x*wsync342(v[1])/342)&255;
            int y=(x+64)&255;
            int shapes[4]={w_sin(x),64-w_abs(y-128),64-x/2,x<128?64:-64};
            int j=v[4]<42?0:v[4]<84?1:2;
            z=shapes[j]+(shapes[j+1]-shapes[j])*(v[4]-42*j)/(j==2?43:42);
            int level=v[6]<=64?v[6]:64+(v[6]-64)*42/100;
            z=(z*level*v[5]+64*w_sin(k*256/97)*(127-v[5]))/(127*64);
            if(z>64)z=64;
            if(z< -64)z=-64;
        }else{
            int dry=w_sin(x),u=dry;
            if(u<0)u=u*(640+9*(v[3]-64))/640;
            u+=u*v[1]*v[1]*10/16129;
            u+=v[2]-64;
            int tri=64-w_abs(((u+64)&255)-128);
            int wet=v[0]==0?tri:v[0]==1?w_sin(u):v[0]==2?((u+64)&127)-64:2*w_abs(tri)-64;
            z=dry+(wet-dry)*(v[1]>=32?127:4*v[1])/127;
        }
        int y=26+z/8;
        if(k)op_line(c,26+k,last,27+k,y);
        last=y;
    }
}
#undef px
#undef op_line
/* Digitone's ARP step widgets, 0x40018b4a. Offsets are signed semitones.
   Keep the positions stable when DIR changes, including random playback. */
static void step27(void *c,int x,int y,int oct){
    ((void(*)(void *,int,int,int,int,int))(oct?0x40114842u:0x40114510u))
        (c,x-2,y-2,x+2,y+2,1);
}
static int offset27(int delta,int extent){
    if(!delta)return 0;
    int dy=(w_abs(delta)*6+extent/2)/extent;
    if(dy<1)dy=1;
    return delta<0?-dy:dy;
}
static void ch_arp(void *c,const int *v){
    int active=v[3],extent=6;
    for(int i=0;i<active;i++){
        int n=w_abs(v[i]-64);
        if(n>extent)extent=n;
    }
    for(int i=0;i<3;i++){
        int x=33+26*i,n=v[i]-64;
        for(int dx=-10;dx<=10;dx+=5)if(dx)px(c,x+dx,43);
        if(i<active){
            int y=43+offset27(n,extent);
            if(w_abs(y-43)>2)op_line(c,x,43,x,y+(n<0?3:-3));
            step27(c,x,y,n%12==0);
        }else op_line(c,x-1,43,x+1,43);
    }
    /* LEN includes the root, whose pitch is always the dotted zero line. */
    char len[2]={'1'+active,0};
    OP_LABEL(c,111,41,len);
}
static void ch_macro27(void *c,const int *v){
    for(int i=0;i<4;i++){
        int x=23+i*26,val=v[i];
        if(v[4]==1||v[4]==2){
            int edge=x+(20*(127+7*val)+1016)/2032;
            op_line(c,x,37,x,49);op_line(c,x,49,edge,49);
            op_line(c,edge,49,edge,37);op_line(c,edge,37,x+20,37);
        }else if(v[4]==3){
            int s=val-64,dy=(w_abs(s)*5+31)/63;
            if(s&&!dy)dy=1;
            int y=43+(s<0?-dy:dy);
            for(int j=0;j<=20;j+=4)px(c,x+j,43);
            op_line(c,x+2,y,x+18,y);
            op_line(c,x+2,y+1,x+18,y+1);
            if(dy>=3)op_line(c,x+10,43,x+10,y);
        }else{
            unsigned state=0x5a35u;
            int prev=43;
            for(int j=0;j<=20;j++){
                state=(state>>1)^((state&1)?0xb400u:0u);
                int y=43+(((int)(state&15)-7)*val)/144;
                if(j)op_line(c,x+j-1,prev,x+j,y);
                prev=y;
            }
        }
    }
}
static void ch_wave27(void *c,const int *v){
 for(int i=0;i<4;i++){
  int x=25+i*25,k=(v[i]*7+63)/127,y=36+chart[k*32]*14/15;
  for(int j=0;j<21;j++){
   int z=36+chart[k*32+j*31/20]*14/15;
   op_line(c,x+j,y,x+j,z);y=z;
  }
 }
}
static void chplot(void *c,int page,int *v){
#undef px
#undef op_line
#define px(c,x,y) px(c,(x)-3,plot25(y))
#define op_line(c,x,y,X,Y) op_line(c,(x)-3,plot25(y),(X)-3,plot25(Y))
 if(!page){
  for(int n=0;n<2;n++){
   int a=27+50*n,y=19+14*v[n*4+3]/127,w=2+10*v[n*4+1]/127;
   for(int i=0;i<2;i++,a+=24){
    op_line(c,a,19,a,y);op_line(c,a,y,a+w,y);op_line(c,a+w,y,a+w,19);op_line(c,a+w,19,a+23,19);
   }
  }
 }else if(page==1){
  int y=19+chart[v[0]*32]*14/15;
  for(int i=0;i<75;i++){
   int z=19+chart[v[0]*32+i*32/75]*14/15;
   op_line(c,27+i,y,27+i,z);y=z;
  }
  for(int i=0;i<20;i++){
   int k=((i*53+i*i*7)%17)*v[7]/290;
   op_line(c,105+i,26-k,105+i,26+k);
  }
 }else if(page==2){
  ch_arp(c,v);
 }else if(v[4])ch_macro27(c,v);
 else ch_wave27(c,v);
}

static int czread(void *view,int j){
 u8 flag;
 return czdecode(j,(GET_VALUE(view,czids[j],&flag)>>8)&127);
}
static void czplot(void *c,void *view,int page,int *v){
 if(page<2){
  for(int n=0;n<2;n++){
   int k=page?czread(view,n):v[n],d=page?v[n]:czread(view,8+n);
   int level=page?v[n+2]:czread(view,10+n),last=26;
   for(int i=0;i<48;i++){
    int t=i%24*256/24,w=czpair[2*k+i/24],u=t;
    int a=128-125*d/127;
    if(w==0)u=t<a?t*128/a:128+(t-a)*128/(256-a);
    if(w==1){int h=t%128;u=(t&128)+(h<a?h*128/a:128);}
    if(w==2){u=t*256/(256-243*d/127);if(u>256)u=256;}
    if(w==3)u=t+(t<128?t:256-t)*d/127;
    if(w==4){int g=t<13?t*128/13:t<128?128+(t-13)*128/115:256;u=t+(g-t)*d/127;}
    int z=-w_sin((u+64)&255);
    if(w>=5){
     int win=w==5?256-t:w==6?256-2*w_abs(t-128):t<128?256:2*(256-t);
     z=(64-w_sin(((127+15*d)*t/127+64)&255))*win/256-64;
    }
    int x=27+n*50+i,y=26+z*level/(127*8);
    if(i){op_line(c,x-1,last,x,y);}last=y;
   }
  }
  return;
 }
 for(int n=0;n<2;n++){
  if(page!=4&&page!=2+n)continue;
  int x=27+(page==4?50*n:0),width=page==4?47:97,last=18,sus=czread(view,14+n);
  int rate[6],level[6],sum=0,elapsed=0;
  for(int i=0;i<6;i++){
   int j=i<4?16+n*8+i:32+n*2+i-4;
   rate[i]=15+(99-czread(view,j));sum+=rate[i];
   level[i]=czread(view,j+4);
  }
  int prev=x;
  for(int i=0;i<6;i++){
   elapsed+=rate[i];
   int end=x+elapsed*width/sum,y=18+level[i]*15/99;
   op_line(c,prev,last,end,y);
   if(i+1==sus)for(int k=18;k<35;k+=3)px(c,end,k);
   if((page==4)==(i>=4)){point25(c,end-3,plot25(y));}
   prev=end;last=y;
  }
 }
}
static void scplot(void *c,int page,const int *v){
 int last=26;
 for(int i=0;i<98;i++){
  int x=page?(i*(v[0]+1)*64/97)&255:i*256/97;
  if(!page)x+=x*(256-x)*(v[2]-64)/16384;
  int w=v[page?2:1],z=w==0?w_sin(x):w==1?64-w_abs(((x+64)&255)-128):w==2?64-x/2:x<128?64:-64;
  if(!page){
   int u=z+(z*6+v[4]-64)*v[3]/127;
   u=64-w_abs(((u+64)&255)-128);
   u+=u*(4096-u*u)*v[5]/1040384;
   z=(z*(127-v[6])+u*v[6])/127;
  }
  int y=26-z/8;
  if(i)op_line(c,26+i,last,27+i,y);
  last=y;
 }
}
#undef px
#undef op_line
static const unsigned char px_map57[][128]={
 {0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,8},
 {15,15,15,15,15,15,15,15,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,23,23,23,23,23,23,23,23},
 {30,30,30,30,30,30,30,30,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,38,38,38,38,38,38,38,38},
 {44,44,44,44,44,44,44,44,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,51,51,51,51,51,51,51,51},
 {57,57,57,57,57,57,57,57,57,57,57,58,58,58,58,58,59,59,59,59,59,59,60,60,60,60,60,60,60,60,60,60,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,64,64,64,65,65,65,65,65,65,65,65,65,65,65,65,65,66,66,66,66,66,66,66,66,66,66,67,67,67,67,67,67,68,68,68,68,68,68,68,69,69,69,69,69,69,69,69,69},
 {70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,72,72,72,72,72,72,72,72,72,72,72,72,72,72,72,72,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,74,74,74,74,74,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,77,77,77,77,77,78,78,78,78,78,78,78,78,78,78,78},
 {79,79,79,79,79,79,79,79,79,79,79,79,79,79,79,79,80,80,80,80,80,80,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,81,82,82,82,82,82,82,82,82,82,82,83,83,83,83,83,83,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,85,86,86,86,86,87,87,87,87,87,87,88,88,88,88,88,88,88,88,88,88,88,88,88,88,88,88},
 {89,89,89,89,90,90,90,90,90,91,91,91,91,91,91,91,92,92,92,92,92,93,93,93,93,93,93,93,94,94,94,94,94,95,95,95,95,95,95,95,96,96,96,96,96,97,97,97,97,97,97,97,98,98,98,98,98,98,99,99,100,101,101,102,102,102,102,102,102,102,103,103,103,103,103,103,104,104,104,104,104,105,105,105,105,105,105,105,106,106,106,106,106,107,107,107,107,107,107,107,108,108,108,108,108,109,109,109,109,109,109,109,110,110,110,110,110,111,111,111,111,111,111,111,111,111,111,111},
 {112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,112,113,113,113,113,113,113,113,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,114,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,115,116,116,116,116,116,116,116,117,117,117,117,117,117,117,117,117,117,117,117,117,117,117,117,117,117,117,118,118,118,118,118,119,119,119,119,119,119,119,119},
 {120,120,120,120,120,120,120,120,120,120,120,120,120,120,120,120,121,121,121,121,121,121,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,122,123,123,123,123,123,123,123,123,123,123,123,123,123,123,123,123,124,124,124,124,124,124,124,124,124,124,124,124,124,124,124,124,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,125,126,126,126,126,126,126,127,127,127,127,127,127,127,127,127,127,127,127,127,127,127,127},
};
static const unsigned char px_bank57[][51]={
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,60,113,224,16,80,64,12,113,128,3,222,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,60,113,224,16,216,64,12,137,128,3,222,0,0,112,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,60,249,224,17,140,64,13,5,128,3,142,0,0,248,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,60,249,224,17,140,64,15,3,128,2,2,0,2,2,0,1,140,0,0,248,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,60,249,224,17,140,64,15,3,128,2,130,0,3,2,0,1,140,0,0,248,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,60,249,224,19,6,64,14,3,128,4,129,0,5,1,0,4,1,0,6,3,0,3,134,0,0,248,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,57,252,224,23,7,64,12,1,128,8,128,128,9,0,128,8,0,128,12,1,128,7,7,0,1,252,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,49,252,96,23,7,64,12,1,128,24,128,192,17,0,64,16,0,64,16,0,64,24,0,192,12,1,128,7,7,0,1,252,0,0,0,0},
 {0,0,0,0,0,0,3,142,0,12,113,128,115,142,112,60,113,224,16,0,64,12,1,160,3,254,0,96,0,48,25,4,192,0,0,0,2,34,0,68,33,16,8,32,128,0,32,0,16,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {248,0,0,32,0,0,32,0,0,32,0,0,32,0,0,32,0,0,32,0,0,32,0,0,32,7,0,32,13,128,248,8,128,136,13,128,136,7,0,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,248,0,0,32,0,0,32,0,0,32,7,0,32,13,128,32,8,128,248,8,128,136,13,128,136,7,0,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,15,128,0,8,192,248,16,64,32,16,64,248,16,64,136,24,192,136,7,128,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,248,0,0,32,15,128,32,8,128,32,28,192,32,24,64,32,16,64,248,24,192,136,8,128,136,7,128,136,7,0,142,2,0,137,4,0,249,248,0},
 {248,0,0,32,0,0,32,0,0,32,0,0,32,15,128,32,24,192,32,52,96,32,40,32,32,32,32,32,32,32,248,48,96,136,24,192,136,15,128,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,0,0,0,0,0,0,0,0,0,15,128,248,24,192,32,20,64,32,40,32,32,32,32,32,32,32,32,32,32,248,16,64,136,24,192,136,15,128,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,0,0,0,0,0,0,15,128,0,56,224,0,36,32,0,104,48,0,64,16,0,64,16,248,64,16,32,96,48,248,32,32,136,56,224,136,15,128,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,0,0,0,15,128,0,24,192,0,36,32,248,104,48,32,64,16,32,64,16,32,64,16,32,64,16,32,96,48,248,32,32,136,24,192,136,15,128,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,15,128,0,24,192,0,36,32,0,40,32,0,64,16,0,64,16,0,64,16,0,64,16,248,64,16,32,32,32,248,32,32,136,24,192,136,15,128,136,7,0,142,2,0,137,4,0,249,248,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,224,0,2,16,49,198,80,206,56,16,64,0,32,127,255,192,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,96,0,0,160,1,224,160,2,16,161,198,80,158,56,16,64,0,32,127,255,192,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,56,0,0,68,1,224,148,2,16,156,2,80,131,14,16,128,240,32,64,0,64,127,255,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,30,0,0,33,0,0,77,1,224,81,2,16,81,2,80,78,198,16,64,56,32,32,0,64,63,255,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,15,0,0,16,128,0,38,64,0,41,65,224,41,66,16,40,66,80,40,166,16,39,24,32,24,0,64,7,255,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7,128,0,8,64,0,19,32,0,20,161,224,20,162,16,20,162,80,20,34,16,20,82,32,19,140,64,12,0,64,3,255,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,3,192,0,4,32,0,9,145,16,18,81,16,20,81,224,20,82,16,21,82,80,20,146,16,20,42,32,19,196,64,12,0,64,3,255,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,3,192,0,4,32,0,9,211,24,18,41,16,20,41,32,21,41,224,21,42,16,21,42,80,21,202,16,20,22,32,19,228,64,12,0,64,3,255,128,0,0,0},
 {0,0,0,0,0,0,3,192,0,4,35,24,9,209,16,18,41,16,20,169,32,21,41,224,21,42,16,21,42,80,21,42,16,21,202,32,20,22,64,19,228,64,12,0,128,3,255,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,0,80,0,0,248,0,1,4,0,2,2,0,2,2,0,2,34,0,2,34,0,2,34,0,4,33,0,4,33,0,15,255,128,0,80,0,0,32,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,0,80,0,0,248,0,1,4,0,2,2,0,2,2,0,2,34,0,2,34,0,2,18,0,4,17,0,4,17,0,15,255,128,0,40,0,0,16,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,0,80,0,0,248,0,1,4,0,10,2,128,18,2,64,18,34,64,18,34,64,10,34,128,4,33,0,4,33,0,15,255,128,0,80,0,0,32,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,0,80,0,0,248,0,1,4,0,10,2,128,18,2,64,18,34,64,18,34,64,10,66,128,4,65,0,4,129,0,15,255,128,1,64,0,0,128,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,32,80,32,64,248,16,129,4,8,138,2,136,146,2,72,146,34,72,82,18,80,10,10,128,4,9,0,4,5,0,15,255,128,0,10,0,0,4,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,32,80,32,64,248,16,129,4,8,138,2,136,146,2,72,146,34,72,82,34,80,10,34,128,4,33,0,4,33,0,15,255,128,0,80,0,0,32,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,32,80,32,64,248,16,129,4,8,138,2,136,146,2,72,146,34,72,82,66,80,10,130,128,5,1,0,6,1,0,15,255,128,5,0,0,2,0,0,0,0,0,0,0,0},
 {0,0,0,0,112,0,32,80,32,64,248,16,129,4,8,138,2,136,146,2,72,146,34,72,82,18,80,10,10,128,4,5,0,4,3,0,15,255,128,0,5,0,0,2,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,1,252,0,2,2,0,4,1,0,9,220,128,8,0,128,15,255,128,4,137,0,4,137,0,4,137,0,4,137,0,4,137,0,8,136,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,1,252,0,2,2,0,5,5,0,9,4,128,8,0,128,15,255,128,4,137,0,4,137,0,4,137,0,4,137,0,4,137,0,8,136,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,1,252,0,2,2,0,5,5,0,9,4,128,8,0,128,15,255,128,4,137,0,8,136,128,8,136,128,8,136,128,8,136,128,16,136,64,0,0,0},
 {0,0,0,0,0,0,0,0,0,1,252,0,2,2,0,5,5,0,9,4,128,8,0,128,8,0,128,15,255,128,4,137,0,8,136,128,8,136,128,8,136,128,8,136,128,16,136,64,0,0,0},
 {0,0,0,0,0,0,0,0,0,1,252,0,2,2,0,5,5,0,9,4,128,8,0,128,8,0,128,15,255,128,4,137,0,8,136,128,9,4,128,9,4,128,8,136,128,16,136,64,0,0,0},
 {0,0,0,0,0,0,0,0,0,1,252,0,2,2,0,5,5,0,9,4,128,8,0,128,8,0,128,15,255,128,4,137,0,8,136,128,17,4,64,17,4,64,16,136,64,32,136,32,0,0,0},
 {0,0,0,0,0,0,1,252,0,2,2,0,5,5,0,9,4,128,8,0,128,8,112,128,8,0,128,15,255,128,4,137,0,8,136,128,17,4,64,17,4,64,16,136,64,32,136,32,0,0,0},
 {0,0,0,0,0,0,1,252,0,2,2,0,5,5,0,9,4,128,8,0,128,8,112,128,8,0,128,15,255,128,4,137,0,24,136,192,33,4,32,33,4,32,32,136,32,64,136,16,0,0,0},
 {0,0,0,0,0,0,1,252,0,2,2,0,69,5,16,41,4,160,8,0,128,8,112,128,8,0,128,15,255,128,4,137,0,24,136,192,33,4,32,33,4,32,32,136,32,64,136,16,0,0,0},
 {0,0,0,0,0,0,1,252,0,2,2,0,69,5,16,41,4,160,8,0,128,8,112,128,8,0,128,15,255,128,4,137,0,25,4,192,34,2,32,33,4,32,33,4,32,64,136,16,0,0,0},
 {0,0,0,1,252,0,2,2,0,5,5,0,73,4,144,40,0,160,8,0,128,8,112,128,8,0,128,15,255,128,4,137,0,25,4,192,34,2,32,33,4,32,33,4,32,64,136,16,0,0,0},
 {0,0,0,1,252,0,2,2,0,5,5,0,73,4,144,40,0,160,8,0,128,8,112,128,8,0,128,15,255,128,12,137,128,17,4,64,98,2,48,65,4,16,65,4,16,128,136,8,0,0,0},
 {0,0,0,33,252,32,34,2,32,5,5,0,73,4,144,40,0,160,8,0,128,8,112,128,8,0,128,15,255,128,12,137,128,17,4,64,98,2,48,65,4,16,65,4,16,128,136,8,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,112,0,0,64,0,1,240,0,1,16,0,31,254,0,160,1,32,224,0,128,166,0,64,224,0,128,144,1,0,15,254,0,33,8,64,90,214,176},
 {0,0,0,0,0,0,0,0,0,0,112,0,0,64,0,1,240,0,1,16,0,31,254,0,224,1,0,160,0,160,166,0,64,160,0,128,208,1,0,15,254,0,0,0,0,33,8,64,90,214,176},
 {0,0,0,0,0,0,0,0,0,0,112,0,0,64,0,1,240,0,1,16,0,31,254,8,224,1,0,160,0,160,166,96,64,160,0,128,208,1,0,15,254,0,0,0,0,33,8,64,90,214,176},
 {0,0,0,0,0,0,0,112,0,0,64,0,1,240,0,1,16,0,31,254,0,160,1,8,224,0,128,166,96,96,224,0,128,144,1,0,15,254,0,0,0,0,0,0,0,33,8,64,90,214,176},
 {0,0,0,0,0,0,0,112,0,0,64,0,1,240,0,1,16,32,31,254,0,160,1,8,224,0,128,166,96,96,224,0,128,144,1,0,15,254,0,0,0,0,0,0,0,33,8,64,90,214,176},
 {0,0,0,0,112,0,0,64,0,1,240,0,1,16,0,31,254,32,224,1,0,160,0,136,166,96,64,160,0,160,208,1,0,15,254,0,0,0,0,0,0,0,0,0,0,33,8,64,90,214,176},
 {0,0,0,0,112,0,0,64,0,1,240,0,1,16,0,31,254,32,224,1,0,160,0,136,166,102,64,160,0,160,208,1,0,15,254,0,0,0,0,0,0,0,0,0,0,33,8,64,90,214,176},
 {0,112,0,0,64,0,1,240,0,1,16,0,31,254,0,160,1,32,224,0,128,166,102,72,224,0,128,144,1,32,15,254,0,0,0,0,0,0,0,0,0,0,0,0,0,33,8,64,90,214,176},
 {0,112,0,0,64,0,1,240,0,1,16,16,31,254,0,160,1,32,224,0,128,166,102,72,224,0,128,144,1,32,15,254,0,0,0,0,0,0,0,0,0,0,0,0,0,33,8,64,90,214,176},
 {0,0,0,0,0,0,0,0,0,0,248,0,1,4,0,2,2,0,2,69,0,4,69,0,4,69,0,4,1,0,4,1,0,4,1,0,4,69,0,4,171,0,7,17,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,248,0,1,4,0,2,2,0,2,69,0,20,69,0,20,69,0,20,1,0,20,1,0,20,1,0,20,69,0,4,171,0,7,17,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,124,0,0,130,0,1,1,0,2,34,128,10,34,128,10,34,128,10,0,128,10,0,128,10,0,128,10,34,128,2,85,128,3,136,128,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,124,0,0,130,0,1,1,0,2,34,128,10,34,128,42,34,128,42,0,128,42,0,128,42,0,128,10,34,128,2,85,128,3,136,128,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,124,0,0,130,0,1,1,0,2,34,144,10,34,136,42,34,136,42,0,136,42,0,136,42,0,144,10,34,128,2,85,128,3,136,128,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,62,0,0,65,0,0,128,128,0,145,80,5,17,72,21,17,72,21,0,72,21,0,72,21,0,80,5,17,64,1,42,192,1,196,64,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,62,0,0,65,0,0,128,128,0,145,80,69,17,72,85,17,72,85,0,72,85,0,72,85,0,80,69,17,64,1,42,192,1,196,64,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,62,0,0,65,0,0,128,128,0,145,80,69,17,72,85,17,72,85,0,72,85,14,72,85,0,80,69,17,64,1,42,192,1,196,64,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,31,0,0,32,128,0,64,64,0,136,176,34,136,168,42,136,168,42,128,40,42,135,40,42,128,48,34,136,160,0,149,96,0,226,32,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,31,0,0,32,128,0,64,64,0,136,176,34,136,168,170,136,168,170,128,40,170,135,40,170,128,48,34,136,160,0,149,96,0,226,32,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,7,192,0,8,32,0,16,16,0,20,80,31,20,80,32,144,16,64,83,144,81,72,32,81,71,192,64,64,0,78,64,0,32,128,0,31,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,7,192,0,8,32,0,16,16,0,20,80,15,148,80,16,80,16,32,51,144,40,168,32,40,167,192,32,32,0,39,32,0,16,64,0,15,128,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,15,128,0,16,64,0,32,32,0,40,160,15,168,160,16,96,32,32,39,32,40,176,64,40,175,128,32,32,0,39,32,0,16,64,0,15,128,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,15,128,0,16,64,0,32,32,0,40,160,7,232,160,8,32,32,16,39,32,20,80,64,20,95,128,16,16,0,19,144,0,8,32,0,7,192,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,31,0,0,32,128,0,64,64,0,81,64,7,209,64,8,64,64,16,78,64,20,96,128,20,95,0,16,16,0,19,144,0,8,32,0,7,192,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,31,0,0,32,128,3,192,64,4,81,64,8,81,64,10,64,64,10,78,64,8,32,128,9,223,0,4,16,0,3,224,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,62,0,0,65,0,3,128,128,20,162,128,40,162,128,74,128,128,42,156,128,24,65,0,9,254,0,4,16,0,3,224,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,62,0,0,65,0,1,128,128,18,162,128,36,162,128,69,128,128,37,156,128,20,65,0,4,254,0,2,8,0,1,240,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,1,252,0,2,130,0,21,1,0,37,69,0,69,69,0,37,1,0,21,57,0,2,130,0,1,252,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,252,0,1,130,0,19,1,0,35,69,0,67,69,0,35,1,0,19,57,0,1,130,0,0,252,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,248,0,1,4,0,18,2,0,34,138,0,66,138,0,34,2,0,18,114,0,1,4,0,0,248,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,248,0,65,4,16,34,2,32,42,138,160,18,138,64,2,2,0,2,114,0,1,4,0,0,248,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,248,0,1,4,0,2,2,64,2,138,32,2,138,16,2,2,32,2,114,64,1,4,0,0,248,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,1,248,0,2,12,0,4,6,64,5,22,32,5,22,16,4,6,32,4,230,64,2,12,0,1,248,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,1,252,0,2,10,0,4,5,64,5,21,32,5,21,16,4,5,32,4,229,64,2,10,0,1,252,0,0,0,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,3,224,0,4,16,0,8,12,0,10,42,64,10,41,32,8,13,16,9,205,32,4,17,64,3,249,0,0,130,0,0,124,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,3,224,0,4,16,0,8,14,0,10,41,64,10,40,160,8,10,144,9,202,160,4,16,192,3,252,128,0,65,0,0,62,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,0,0,0,7,192,0,8,32,0,16,30,0,20,81,0,20,80,128,16,18,128,19,146,128,8,32,128,7,220,128,0,65,0,0,62,0,0,0,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,7,192,0,8,32,0,16,16,0,20,80,0,20,95,0,16,16,128,19,144,64,8,49,64,7,209,64,0,64,64,0,78,64,0,32,128,0,31,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,16,64,0,32,32,0,40,160,0,40,191,0,32,32,128,39,32,64,16,81,64,15,209,64,0,64,64,0,78,64,0,32,128,0,31,0,0,0,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,16,64,0,32,32,0,40,160,0,40,175,128,32,48,64,39,32,32,16,104,160,15,168,160,0,32,32,0,39,32,0,16,64,0,15,128,0,0,0,0,0,0},
 {0,0,0,0,0,0,31,0,0,32,128,0,64,64,0,81,64,0,81,79,128,64,80,64,78,96,32,32,168,160,31,40,160,0,32,32,0,39,32,0,16,64,0,15,128,0,0,0,0,0,0},
 {0,0,0,0,0,0,31,0,0,32,128,0,64,64,0,81,64,0,81,71,192,64,72,32,78,80,16,32,148,80,31,20,80,0,16,16,0,19,144,0,8,32,0,7,192,0,0,0,0,0,0},
 {9,36,128,9,36,128,9,36,128,22,219,64,22,219,64,22,219,64,32,0,32,32,0,32,33,4,32,33,4,32,64,0,16,64,0,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,9,36,128,9,36,128,9,36,128,22,219,64,22,219,64,22,219,64,32,0,32,33,4,32,33,4,32,64,0,16,64,0,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,0,0,0,9,36,128,9,36,128,10,170,128,22,219,64,22,219,64,32,0,32,33,4,32,33,4,32,64,0,16,64,0,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,9,36,128,9,36,128,22,219,64,22,219,64,32,0,32,33,4,32,33,4,32,64,0,16,64,136,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,9,36,128,10,170,128,22,219,64,32,0,32,33,4,32,33,4,32,64,0,16,64,136,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,9,36,128,10,170,128,54,219,96,33,4,32,33,4,32,64,0,16,64,136,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,15,255,128,16,0,64,32,0,32,33,4,32,33,4,32,64,0,16,64,136,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,15,255,128,16,0,64,32,0,32,33,4,32,34,138,32,64,0,16,64,136,16,32,112,32,32,0,32,31,255,192,14,3,128,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,0,40,32,0,73,80,0,73,95,0,81,3,0,81,1,0,81,127,0,10,60,0,12,120,0,8,0,0,8,32,0,8,32,0,15,192,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,0,40,32,0,73,80,0,73,95,0,81,3,0,81,1,0,81,127,0,10,32,0,12,60,0,8,120,0,8,32,0,8,32,0,15,192,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,0,40,32,0,73,80,0,73,95,0,81,3,0,81,1,112,81,127,0,10,32,0,12,60,0,8,120,0,8,32,0,8,32,0,15,192,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,0,40,32,0,73,80,0,73,95,0,81,3,0,81,1,112,81,127,0,10,64,0,12,32,0,8,60,0,8,120,0,8,32,0,15,192,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,16,40,32,32,73,80,64,73,95,0,81,3,0,81,1,112,81,127,0,10,64,0,12,32,0,8,60,0,8,120,0,8,32,0,15,192,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,16,40,32,32,73,80,64,73,95,0,81,3,0,81,1,112,81,127,0,10,64,0,12,32,0,8,32,0,8,60,0,8,120,0,15,192,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,16,40,32,32,73,80,64,73,95,0,81,3,0,81,1,112,81,127,0,10,64,0,12,32,64,8,32,32,8,60,16,8,120,0,15,192,0,0,0,0},
 {0,0,0,0,0,0,15,128,0,24,64,16,40,32,32,73,80,64,73,95,0,81,3,0,81,1,112,81,127,0,10,64,0,12,64,64,8,32,32,8,32,16,8,60,0,15,248,0,0,0,0},
};
/* PixelLab: 21 x 17 pixels above the stock caption, no redraw timer. */
static void sprite57(void *c,int x,int y,int k,int value){
    const unsigned char *src=px_bank57[px_map57[k][(unsigned)value&127]];
    for(int r=0;r<17;r++){
        u32 bits=((u32)src[0]<<16)|((u32)src[1]<<8)|src[2];
        src+=3;
        for(int i=0;bits;i++,bits=(bits<<1)&0xffffffu)
            if(bits&0x800000u)px(c,x-10+i,y+8-r);
    }
}
/* Each icon has 21 x 17 pixels above the native 7px caption. */
static void dr_ring(void *c,int x,int y,int r){
 int b=r;
 for(int a=0;a<=b;a++){
  if(a*a+b*b>r*r+b)b--;
  for(int s=-1;s<=1;s+=2)for(int t=-1;t<=1;t+=2){
    px(c,x+s*a,y+t*b);px(c,x+s*b,y+t*a);
  }
 }
}
static void dr_icon(void *c,int x,int y,int d,int j,int v){
 #define DL(a,b,u,w) op_line(c,x+(a),y-(b),x+(u),y-(w))
 #define DP(a,b) px(c,x+(a),y-(b))
 int n=(12*v+63)/127;
 /* DN2 OS 1.11 draw callbacks at record +32. Final argument selects
    the normal upright widget for both rows. */
 if(j==0||j==2||j==4||j==8||j==9||j==13||j==14||j==15){
  int left=x-9,base=y-8;
  if(j==0&&(v<4||v>124)){
   /* WaveTone covers -60..60. Clip the source rectangle at either
      edge of the same stock pitch strip for our wider tuning range. */
   int skip=v<4?4-v:0,src=v<4?0:v-4;
   int width=19-skip-(v>124?v-124:0);
   bitmap25(c,0x44646fd0,left-1,base+1);
   ((void(*)(void*,u32,int,int,int,int,int,int))0x40115974u)
       (c,0x44647630,left+skip,base+6,src,0,width,5);
   return;
  }
  u32 fn=j==0?0x400bd30au:j==8?0x400c0970u:j==14?0x400bbf86u:
         j==15?0x400c08fcu:0x400bc884u;
  ((void(*)(int,int,void*,int,int,int))fn)(0,v<<8,c,left,base,0);
  return;
 }
 if(j==1){
  int m=(v*3+63)/127;
  if(!d){
   dr_ring(c,x,y+1,m==1?5:m==2?4:6);dr_ring(c,x,y+1,m==2?1:m==3?4:m==1?3:2);
   DL(-8,5,-5,2);DL(8,5,5,2);
  }else if(d==1){
   if(m==1){
    for(int i=-2;i<=2;i++)DL(i*2,i?1:-2,i*4,-7+w_abs(i));
    DL(-6,3,6,3);DL(-6,4,6,4);
   }else{
    DL(-8,-7,4,0);DL(8,-7,-4,0);
    DL(-9,-1,9,-1);DL(-9,5-m,9,5-m);
    for(int a=-9;a<=9;a+=18)DL(a,-1,a,5-m);
    if(!m)for(int i=-6;i<=6;i+=4)DL(i,1,i,3);
   }
  }else{
   DL(0,-7,0,5);
   for(int i=0;i<(m==2?1:2);i++){
    int h=i?1:m==1?-6:-3,r=m==3?6:10;
    DL(-r,h+3,0,h);DL(0,h,r,h+3);DL(-r,h+3,r,h+3);
   }
  }
  for(int i=0;i<4;i++)DL(i*5-9,8,i*5-9+(m==i?3:0),8);
 }else if(j==3){
  int last=0;
  for(int i=0;i<=19;i++){
   int z=5-(n*(19-i)*(19-i)*(19-i)+3429)/6859;
   if(i)DL(i-11,last,i-10,z);
   last=z;
  }
  for(int a=4-n;a<=6-n;a++)DL(-10,a,-8,a);
 }else if(j==5&&d==2){
  for(int a=-1;a<=1;a+=2)for(int i=0;i<3;i++){
   int u=a*(1+i+(n*i+2)/4);DL(u,-6+i,u,6-i);
  }
 }else if(j==5||j==6){
  for(int l=0;l<=(j==6);l++){
   int last=0;
   for(int i=0;i<=20;i++){
    int s=w_sin((i*(l?192+v*3:256)/20)&255);
    int z=j==6?(l?4:-4)-3*s/64:-s*(6+n)/(64+w_abs(s)*n/6);
    if(i)DL(i-11,last,i-10,z);
    last=z;
   }
  }
 }else if(j==7){
  for(int i=0;i<7;i++){
   int a=3+i,b=6-i*2;
   if(i<(v*7+63)/127){DL(-a,b,a,b);}else{DP(-a,b);DP(a,b);}
  }
 }else if(j==10||j==11){
  int z=(v*14+63)/127-7,h=j==10?-6:6;
  DL(-10,h,z-3,h);DL(z-3,h,z+3,-h);DL(z+3,-h,10,-h);
  for(int i=-1;i<=1;i++)DL(z-1,i,z+1,i);
 }else{
  DL(-10,5,-4,5);DL(-4,5,-1,5-n);DL(-1,5-n,2,7);DL(2,7,4,5);DL(4,5,9,5);
 }
 #undef DP
 #undef DL
}

/* Drum TYPE shares the 15-pixel vertical span of TUNE and DEC. */
static void dr_type61(void *c,int x,int y,const char *s){
    label25(c,x,y-2,s);
    for(int dir=-1;dir<=1;dir+=2){
        op_line(c,x-10,y+dir*7,x+10,y+dir*7);
        op_line(c,x+dir*11,y-6,x+dir*11,y+6);
    }
}
static void dr_click61(void *c,int x,int y,int v){
    int h=(v*14+63)/127,hi=y+(h+1)/2,lo=y-h/2;
    op_line(c,x-8,y,x-8,hi);
    op_line(c,x-8,hi,x-5,hi);
    op_line(c,x-5,hi,x-5,lo);
    op_line(c,x-5,lo,x,lo);
    op_line(c,x,lo,x,y);
    op_line(c,x,y,x+8,y);
}
static void dr_snap61(void *c,int x,int y,int v){
    px(c,x,y);
    if(!v)return;
    int r=1+(v*7+63)/127,d=(r*3+2)/4;
    for(int a=-1;a<=1;a+=2){
        op_line(c,x+a*((r+1)/2),y,x+a*r,y);
        op_line(c,x,y+a*((r+1)/2),x,y+a*r);
        for(int b=-1;b<=1;b+=2)
            for(int i=1+d/2;i<=d;i++)px(c,x+a*i,y+b*i);
    }
}
/* SYN 2 C+D. Low frequencies on the left. Both independent corners
   stay visible even when the pass bands no longer overlap. */
static void dr_band63(void *c,int lp,int hp,int meter){
    int l=74,r=meter?96:122,w=r-l-4;
    int a=l+2+(hp*w+63)/127,b=l+2+(lp*w+63)/127;
    for(int x=l;x<=r;x++){
        int p=2*(x-a),q=2*(b-x),h=7+(p<q?p:q);
        if(h>14)h=14;
        if(h<0)h=0;
        if(x>l){
            int prev=7+(p-2<q+2?p-2:q+2);
            if(prev<0)prev=0;
            if(prev>14)prev=14;
            op_line(c,x-1,36+prev,x,36+h);
        }
        if(!(x&1))for(int k=2+(x&2);k<h-1;k+=4)px(c,x,36+k);
    }
    for(int k=-1;k<=1;k++){
        px(c,a+k,35);px(c,b+k,51);
    }
    px(c,a,36);px(c,b,50);
}
/* SYN tiles, ColdFire only. Coordinates relative to the 21 x 17 icon. */
#define SL(a,b,u,w) op_line(c,x+(a),y+(b),x+(u),y+(w))
#define SP(a,b) px(c,x+(a),y+(b))
static int shape40(int k,int a){
 a&=255;
 if(!k)return w_sin(a);
 if(k==1)return 64-w_abs(((a+64)&255)-128);
 if(k==2)return 64-a/2;
 return a<128?64:-64;
}
static void osc40(void *c,int x,int y,int k,int v){
 int last=0;
 for(int i=0;i<=20;i++){
  int a=i*255/20,z=0;
  if(k==0){
   int seg=v<42?0:v<84?1:2,span=seg==2?43:42,d=v-42*seg;
   z=(shape40(seg,a)*(span-d)+shape40(seg+1,a)*d)/span;
  }else if(k==1)z=shape40(v,a);
  else if(k==2)z=(chart[32*v+i*31/20]*8-60);
  else if(k==3)z=w_sin((a*wsync342(v)/342)&255);
  else if(k==4)z=w_sin((a*(v+1)/4)&255);
  else if(k==5){
   int u=(w_sin(a)*(64+v*3)/64+64)&255;
   z=64-w_abs(u-128);
  }else if(k==6){
   int u=3+w_sin(a)*3/64;
   z=w_sin((a+v*u/3)&255);
  }else if(k==7)z=w_sin(a)*(127-v*(255-a)/255)/127;
  else if(k==8){
   int cut=15+v*225/127;
   z=w_sin(a<cut?a*128/cut:128+(a-cut)*128/(256-cut));
  }else{
   int u=a*2;
   z=v==0?shape40(1,u):v==1?w_sin(u):v==2?shape40(2,u):2*w_abs(w_sin(u))-64;
  }
  z=z*7/64;
  if(i)SL(i-11,last,i-10,z);
  last=z;
 }
}
static void spec40(void *c,int x,int y,int j,int v){
 if(j==0){
  int seg=v/18,last=0;
  if(seg>6)seg=6;
  int t=v-wsteps[seg],n=wsteps[seg+1]-wsteps[seg];
  for(int i=0;i<=20;i++){
   int b=seg*32+((i*32+10)/20&31);
   int z=(wpreview[b]*(n-t)+wpreview[b+32]*t)/(9*n);
   if(i)SL(i-11,last,i-10,z);
   last=z;
  }
 }else if(j<=2){
  int mid=j==1?(v*14+63)/127-7:0;
  int width=j==2?1+v*9/127:4,last=0;
  for(int i=-10;i<=10;i++){
   int dist=i-mid;
   int h=14*width*width/(width*width+dist*dist)-7;
   if(i>-10)SL(i-1,last,i,h);
   last=h;
  }
  for(int h=-7;h<=3;h+=3)SP(mid,h);
 }else if(j==3){
  int tilt=(v-64)*7/64;
  SL(-10,-tilt,10,tilt);
  SL(-1,1,1,1);SL(-1,-1,1,-1);
  for(int i=-6;i<=6;i+=3)SP(0,i);
 }else if(j==4){
  for(int i=0;i<10;i++){
   int h=1+((i&1)?v:127-v)*13/127;
   SL(i*2-9,-7,i*2-9,h-7);
  }
 }else if(j==5){
  int b=7-14*v/127;
  for(int i=-10;i<=5;i+=5){
   SL(i,7,i+1,7);SL(i+1,7,i+2,b);SL(i+2,b,i+3,b);SL(i+3,b,i+4,7);SL(i+4,7,i+5,7);
  }
 }else if(j==6){
  int z=(v*6+63)/127-3;
  SL(-10,-7,-10,7);
  for(int i=-3;i<=4;i+=7){
   SL(i+z,-7,i+z,4);SP(i,7);SP(i,6);
  }
 }else{
  int last=0;
  for(int i=0;i<=20;i++){
   int h=w_sin(i*256/20)*v*7/(127*64);
   if(i)SL(i-11,last,i-10,h);
   last=h;
  }
 }
}
static int czshape40(int w,int t,int d){
 int a=128-125*d/127,u=t;
 if(w==0)u=t<a?t*128/a:128+(t-a)*128/(256-a);
 if(w==1){int h=t%128;u=(t&128)+(h<a?h*128/a:128);}
 if(w==2){u=t*256/(256-243*d/127);if(u>256)u=256;}
 if(w==3)u=t+(t<128?t:256-t)*d/127;
 if(w==4){int g=t<13?t*128/13:t<128?128+(t-13)*128/115:256;u=t+(g-t)*d/127;}
 if(w<5)return -w_sin((u+64)&255);
 int win=w==5?256-t:w==6?256-2*w_abs(t-128):t<128?256:2*(256-t);
 return (64-w_sin(((127+15*d)*t/127+64)&255))*win/256-64;
}
static void czcell40(void *c,void *view,int x,int y,int j,int v,const int *row){
 if(j<=1||j==8||j==9){
  int w=j<2?v:czread(view,j-8),d=j<2?88:v,last=0;
  int both=czpair[2*w]!=czpair[2*w+1];
  for(int i=0;i<=20;i++){
   int half=both&&i>=10;
   int t=both?(i-half*10)*255/10:i*255/20;
   int z=czshape40(czpair[2*w+half],t,d)*7/64;
   if(i)SL(i-11,last,i-10,z);
   last=z;
  }
 }else if(j==2||j==3){
  static const char *const modes[]={"A","B","A+A","A+B","OFF","RING","NOIS"};
  label25(c,x,y-3,modes[v+(j==3?4:0)]);
  SL(-10,-7,10,-7);SL(-10,7,10,7);
 }else if(j==4||j==5)dr_icon(c,x,y,0,0,(j==4?40:28)+v);
 else if(j==6)dial25(c,x-9,y-8,(v*127+60)/120,1);
 else if(j==7)dial25(c,x-9,y-8,v,0);
 else if(j==10||j==11)dr_icon(c,x,y,0,15,v);
 else if(j==12||j==13)switch25(c,x-9,y-8,v);
 else if(j<16){
  for(int a=1;a<=6;a++){
   int h=a==v?6:1;
   SL(a*3-11,-h,a*3-11,h);SL(a*3-10,-h,a*3-10,h);
  }
 }else if(j&4)dr_icon(c,x,y,0,15,(v*127+49)/99);
 else{
  /* The upper row shows the transition to the level directly below. */
  int i=j&3,start=i?row[i+3]:0;
  if(j>=32)start=(i&1)?row[i+3]:czread(view,i?31:23);
  int a=start*14/99-7,b=row[i+4]*14/99-7,end=8-v*16/99;
  SL(-10,a,end,b);SL(end,b,10,b);
  for(int h=-7;h<=7;h+=3)SP(end,h);
  SL(end-1,b,end+1,b);SL(end,b-1,end,b+1);
 }
}
static void syn40(void *c,void *view,int x,int y,int kind,int j,const int *row){
 int v=row[j&7];
 if(kind==5){czcell40(c,view,x,y,j,v,row);return;}
 if(kind==4){
  if(j==0||j==4||j==9)dr_icon(c,x,y,0,0,v);
  else if(j==3||j==7||j==10)dr_icon(c,x,y,0,15,v);
  else if(j==1||j==5){
   int e=-8+v*16/127;
   SL(-10,-6,-10,6);SL(-10,6,e,6);SL(e,6,e,-6);SL(e,-6,10,-6);
  }else if(j==2||j==6){
   int e=v*8/127;
   SL(-10,6,e,6);SL(e,6,e,-6);SL(e,-6,10,-6);
   for(int a=-6;a<=6;a+=3)SP(-e,a);
   SL(-e,0,e,0);
  }else if(j==8)osc40(c,x,y,2,v);
  else if(j==12)switch25(c,x-9,y-8,v);
  else if(j==14||j==15)dr_icon(c,x,y,0,j==14?9:8,v);
  else dial25(c,x-9,y-8,v,0);
  return;
 }
 if(kind==6){
  if(!j||j==7||j==15)dr_icon(c,x,y,0,j?15:0,v);
  else if(j==1||j==10)osc40(c,x,y,1,v);
  else if(j==2)osc40(c,x,y,8,v);
  else if(j==3||j==14)osc40(c,x,y,5,v);
  else if(j==8)osc40(c,x,y,4,v);
  else if(j==11)switch25(c,x-9,y-8,v);
  else if(j==12||j==13)osc40(c,x,y,j==12?6:7,v);
  else dial25(c,x-9,y-8,v,j==4||j==9);
  return;
 }
 if(j<8)spec40(c,x,y,j,v);
 else if(j==8||j==15)dr_icon(c,x,y,0,0,(v+6400)/100);
 else if(j==7||j==10||j==14)dr_icon(c,x,y,0,15,v);
 else if(j==11)dr_icon(c,x,y,0,8,v);
 else if(j==9||j==12)osc40(c,x,y,j==9?3:0,v);
 else if(j==16||j==17||j==19)osc40(c,x,y,j==16?9:j==17?5:8,v);
 else dial25(c,x-9,y-8,v,j==18);
}
#undef SL
#undef SP
/* Three upper knobs share a preview. The fourth selects operating mode. */
static void motion45(void *c,int page,const int *v){
    int last=0;
    for(int i=0;i<=70;i++){
        int z;
        if(page==2){
            int a=5+v[0]*22/127,b=5+v[1]*22/127,h=1+v[4]*14/127;
            int k=i*(a+b+h)*128/70;
            int u=k<a*128?k/a:k<(a+h)*128?128:128-(k-(a+h)*128)/b;
            u-=(v[2]-64)*u*(128-u)/8192;
            z=u*16/128;
        }else{
            static const signed char seq[]={-5,6,1,-7,4,-3,7,-4,2,6,-6,3};
            int span=v[3]==1?72:22-v[0]*15/127;
            int j=i/span,k=i%span;
            int glide=1+(span-1)*v[1]/127;
            if(v[3]==3)glide=span;
            int a=seq[j],b=seq[j+1];
            if(v[3]==4){a=(seq[j]+seq[j+1])/2;b=(seq[j+1]+seq[j+2])/2;}
            int y=k>=glide?b:a+(b-a)*k/glide;
            z=8+y*v[4]/127+(v[2]-64)/8;
            if(z<0)z=0;
            if(z>16)z=16;
        }
        if(i)op_line(c,23+i,35+last,24+i,35+z);
        last=z;
    }
}

/* 128x64. Origin is at the lower left. All SYN glyphs live inside the
   23x17 area above their caption, except for the shared XY and focus plots. */
static void vxy119(void *c,int a,int b){
    int x=57+(30*a+63)/127,y=48-(10*b+63)/127;
    label25(c,49,46,"A");label25(c,95,46,"B");
    label25(c,49,35,"C");label25(c,95,35,"D");
    op_line(c,55,35,89,35);op_line(c,55,51,89,51);
    op_line(c,54,36,54,50);op_line(c,90,36,90,50);
    for(int z=56;z<90;z+=2)if(w_abs(z-x)>2)px(c,z,y);
    for(int z=37;z<=49;z+=2)if(w_abs(z-y)>2)px(c,x,z);
    for(int z=-1;z<=1;z++)column(c,x+z,y-1,y+1);
    px(c,72,50);px(c,72,36);px(c,55,43);px(c,89,43);
}
static void wave119(void *c,int x,int y,int n){
    /* One cycle from the first bank used by the oscillators, at 21 points. */
    static const signed char w[4][21]={{0, 33, 67, 90, 107, 112, 107, 90, 67, 33, 0, -33, -67, -90, -107, -112, -107, -90, -67, -33, 0}, {0, 22, 47, 68, 93, 112, 93, 68, 47, 22, 0, -22, -47, -68, -93, -112, -93, -68, -47, -22, 0}, {0, 91, 83, 75, 61, 48, 39, 29, 22, 11, 0, -11, -22, -29, -39, -48, -61, -75, -83, -91, 0}, {0, 97, 100, 98, 95, 91, 95, 98, 100, 97, 0, -97, -100, -98, -95, -91, -95, -98, -100, -97, 0}};
    int k=n<42?0:n<84?1:2,t=n-42*k,d=42+(k==2),last=0;
    for(int i=0;i<=20;i++){
        int z=w[k][i]*(d-t)+w[k+1][i]*t;
        int h=(z+(z<0?-d*8:d*8))/(d*16);
        if(i)op_line(c,x+i-11,y+last,x+i-10,y+h);
        last=h;
    }
}
static void interval119(void *c,int x,int n,const char *text){
    int d=(48*n+63)/127-24;
    label25(c,x,44,text);
    for(int t=-2;t<=2;t++)column(c,x+5*t,35,35+(t==0?3:1));
    int z=x+(10*d+(d<0?-12:12))/24;
    op_line(c,x,37,z,37);column(c,z,36,39);
    op_line(c,z-1,39,z+1,39);
}
/* The upper line is the DSP's triangular attenuation window. The eight
   stems show the programmed partial levels through that window, including
   odd/even balance and tilt. No audio or filter state is read. */
static void spec119(void *c,void *view,const int *v,int cpu){
    int step=cpu?6:9,base=cpu?51:53;
    int inv=127-v[2],slope=120+1400*inv*inv/16129;
    int center=7*v[1],pos=base+(center*step+63)/127;
    op_line(c,pos-2,51,pos+2,51);op_line(c,pos-1,50,pos+1,50);px(c,pos,49);
    int last=0;
    for(int t=0;t<=step*7;t++){
        int m=w_abs(127*t-center*step)*slope/step;
        if(m>127000)m=127000;
        int gain=127-(m*v[3]+63500)/127000;
        int high=36+(gain*11+63)/127;
        if(t)op_line(c,base+t-1,last,base+t,high);
        last=high;
        if(t%step==0){
            int i=t/step,x=base+t;
            u8 flag=0;
            int h=(GET_VALUE(view,drids[8+i],&flag)>>8)&127;
            if(i==2||i==5)h=(h*(127-((GET_VALUE(view,231,&flag)>>8)&127))+63)/127;
            if(i){int sh=((GET_VALUE(view,230,&flag)>>8)&127)-64;x+=sh*(step/2)/64;}
            int balance=(i&1)?128-v[4]:v[4];
            if(balance>64)balance=64;
            h=(h*balance+32)/64;
            h=(h*(512+(2*i-7)*(v[5]-64))+256)/512;
            if(h>127)h=127;
            int height=(h*gain*9+8064)/16129;
            if(h&&gain>16&&!height)height=1;
            if(height>high-36)height=high-36;
            if(height)for(int d=-1;d<=1;d++)column(c,x+d,35,34+height);
            else px(c,x,35);
        }
    }
}
/* Same layer cutoff curve on OP-4 and TWIN, relative to the encoder row. */
static void layer_filter121(void *c,int cx,int y,int value){
    int d=w_abs(value-64),dir=value<64?1:-1,k=cx+dir*(7-d*14/64);
    op_line(c,cx-8*dir,y+20,k,y+20);
    op_line(c,k,y+20,cx+8*dir,y+(d?10:20));
}
static void inh119(void *c,int x,int y,int v){
    for(int k=0;k<6;k++){
        int z=x-9+2*k+(k*k*k*v+960)/1920;
        column(c,z,y+9,y+21-k);
    }
    op_line(c,x-10,y+8,x+10,y+8);
}
static void partial119(void *c,int x,int y,int n){
    /* Slider with thirteen positions. Leave one pixel of air around the cap. */
    int p=y+9+(n?1+((n-1)*11+63)/126:0);
    for(int i=0;i<5;i++){
        int a=i&1?6:5;
        op_line(c,x-8,y+7+4*i,x-a,y+7+4*i);
        op_line(c,x+a,y+7+4*i,x+8,y+7+4*i);
    }
    column(c,x,y+7,p-2);column(c,x,p+2,y+23);
    op_line(c,x-3,p-1,x+3,p-1);op_line(c,x-3,p+1,x+3,p+1);
    if(n)op_line(c,x-4,p,x+4,p);
    else{px(c,x-4,p);px(c,x+4,p);}
}

void tw_samples111(void *,void *,int);
/* CYCLE is monochrome. Limit all direct writes to its 128x54 content area.
   The system title and track strip are never targets of these helpers. */
static void cydot134(void *c,int x,int y){
    if((unsigned)(x-20)>=104u||(unsigned)y>=54u)return;
    u32 *a=c,*p=(u32 *)a[4];
    if(!p||a[1]!=128||a[2]<54||a[3]<2)return;
    p[x*a[3]+(y>>5)]|=0x80000000u>>(y&31);
}
static void cycol134(void *c,int x,int y,int end){
    for(;y<=end;y++)cydot134(c,x,y);
}
static void cyline134(void *c,int x,int y,int x2,int y2){
    int dx=x2-x,dy=y2-y,n=w_abs(dy);
    if(n<dx)n=dx;
    /* Segments join from left to right. Use the grid renderer’s integer rounding. */
    for(int i=0;i<n;i++)cydot134(c,x+dx*i/n,y+dy*i/n);
    cydot134(c,x2,y2);
}
/* 0..1024. The fourth-power envelope and loop shapes match the SHARC. */
static int shape134(int mode,int t){
    if(mode==2||mode==6)return 1024-w_abs(2*t-1024);
    if(mode==7)return t<512?1024:0;
    if(mode==0||mode==1||mode==5)t=1024-t;
    if(mode==0||mode==4){
        t=(t*t+512)>>10;
        t=(t*t+512)>>10;
    }
    return t;
}
/* Six pixels above the H caption. Single sweep, two cycles, or held steps. */
static void glyph134(void *c,int mode){
    int last=0;
    for(int x=0;x<=16;x++){
        int t=x*64;
        if(mode>=5&&x<16)t=(x&7)*128;
        int y=(shape134(mode,t)*5+512)>>10;
        if(mode==9){
            static const u8 path[]={1,2,3,5,4,3,2,1,2,2,3,4,3,2,1,1,0};
            y=path[x];
        }
        if(mode==11){
            static const u8 path[]={2,4,5,5,3,2,1,2,4,5,3,1,0,0,1,2,2};
            y=path[x];
        }
        if(mode==10)y=x<3?1:x<7?4:x<10?2:x<14?5:0;
        if(x)cyline134(c,102+x,7+last,103+x,7+y);
        last=y;
    }
}
typedef struct {u32 key,hit,last,ticks,period,seed;} Preview134;
static Preview134 cy_preview134[2] DATA134={{0}};
static int value131(const volatile u8 *sample,int i);
static int cross135(const int *v,int phase){
    int slot=v[8];
    u32 bytes=*(const volatile u32 *)(0x468a0000u+72u*slot);
    if(bytes<4160||bytes>262208||((bytes-64)&4095))return 0;
    int n=((bytes-64)>>12)-1,q=v[9]*n,j=q/127,k=q%127;
    const volatile u8 *a=(const volatile u8 *)(0x468d3000u+(slot*64u+j)*12u);
    const volatile u8 *b=j==n?a:a+12;
    int i=phase*24>>10,h=(i+1)%24,f=(phase*24)&1023;
    int l=(127-k)*value131(a,i)+k*value131(b,i),r=(127-k)*value131(a,h)+k*value131(b,h);
    return (l*(1024-f)+r*f+952)/1905;
}
static int motion134(int page,const int *v){
    int mode=v[7],depth=v[6]-64,pos=v[2],spd=v[4];
    u32 track=UI_TRACK+1u,now=FRAMES_NOW,hit=cy_hit134;
    cy_drawn134=now;cy_seen134=hit;
    if(!depth||track>16||(!pos&&depth<0)||(pos==127&&depth>0)){
        cy_preview134[page].key=0;
        return pos;
    }
    cy_watch134=track;cy_painted134=1;
    Preview134 *p=cy_preview134+page;
    u32 period;
    if(mode<5)period=(3u*cy_ms134[spd]+1)/2;
    else{
        /* Beats in forty-eighths. Scale 90000 ticks/minute by BPM x120. */
        static const unsigned short beat48[]={3,6,8,12,16,24,32,36,48,72,96,144,192,384,768,1536};
        u32 bpm=*(volatile unsigned short *)0x80005f38u;
        if(bpm<1200||bpm>48000)bpm=14400;
        period=(225000u*beat48[spd>>3]+bpm/2)/bpm;
    }
    u32 key=(track<<24)|(v[3]<<16)|(mode<<8)|(mode<5?spd:0);
    u32 dt=now-p->last;
    int start=p->key!=key||!p->period||p->hit!=hit;
    if(start){
        p->ticks=(p->key==key && p->hit!=hit && now-hit<1500u)?now-hit:0;
        p->seed=(now^0x837ab31u)+page;
    }else if(p->ticks<period||mode>=5||p->period!=period){
        if(p->period!=period)p->ticks=((p->ticks*1024u/p->period)*period)>>10;
        p->ticks+=dt;
    }
    p->period=period;p->key=key;p->hit=hit;p->last=now;
    if(mode<5){
        if(p->ticks>=period)p->ticks=period;
    }else if(p->ticks>=period||start){
        p->ticks%=period;
        p->seed=p->seed*1664525u+1013904223u;
    }
    cy_moving134=mode>=5||p->ticks<period;
    int t=p->ticks*1024u/period;
    int amt=shape134(mode,t);
    int a=p->seed>>22,b=(p->seed*1664525u+1013904223u)>>22;
    if(mode==9)amt=a+((b-a)*t)/1024;
    if(mode==10)amt=a;
    if(mode==11)amt=cross135(v,t);
    int n=pos+(depth*127*amt+(depth<0?-32256:32256))/64512;
    return n<0?0:n>127?127:n;
}
static int value131(const volatile u8 *sample,int i){
    int n=sample[i>>1];return (i&1)?(n&15):(n>>4);
}
static void plot134(void *c,int page,const int *v){
    int slot=v[3];
    const volatile u8 *rec=(const volatile u8 *)(0x468a0000u+72u*slot);
    u32 bytes=*(const volatile u32 *)rec;
    int valid=bytes>=4160 && bytes<=262208 && !((bytes-64)&4095);
    int pos=valid?motion134(page,v):v[2];
    if(valid){
        int frames=(bytes-64)>>12;
        int q=pos*(frames-1),frame=q/127,t=q%127;
        const volatile u8 *a=(const volatile u8 *)(0x468d3000u+(slot*64u+frame)*12u);
        const volatile u8 *b=frame+1<frames?a+12:a;
        int last=0;
        for(int i=0;i<=24;i++){
            int j=i%24,u=value131(a,j),z=value131(b,j);
            int y=20+(((127-t)*u+t*z)*19+952)/1905;
            if(i)cyline134(c,20+4*i,last,24+4*i,y);
            last=y;
        }
    }else label25(c,72,27,"EMPTY");
    int m=25+(94*pos+63)/127,base=25+(94*v[2]+63)/127;
    for(int x=25;x<=119;x+=2)if(w_abs(x-m)>2)cycol134(c,x,15,16);
    if(w_abs(m-base)>2)cycol134(c,base,14,17);
    cycol134(c,m-1,14,17);cycol134(c,m+1,14,17);cydot134(c,m,14);cydot134(c,m,17);
}
/* The midpoint of a warped period moves left or right of the centre.
   SLW is a smoothed position step. Compress the time axis so the slowest
   response fits a single cell. All coordinates here are inside E through H. */
static void sub134(void *c,int x,int slew,int n){
    if(!slew){
        static const signed char sin64[]={0,1,1,2,3,3,4,4,5,5,6,6,6,7,7,7,7,7,7,7,6,6,6,5,5,4,4,3,3,2,1,1,0};
        int y0=16,best=513,mid=x;
        for(int i=9;i<=23;i+=2)cydot134(c,x,i);
        for(int j=0;j<=20;j++){
            int u=(j*1024+10)/20;
            u+=((n-64)*15*u*(1024-u))/1048576;
            int d=w_abs(u-512),t=(u+8)>>4;
            if(d<best){best=d;mid=x+j-10;}
            int y=16+(t>32?-sin64[t-32]:sin64[t]);
            if(j)cyline134(c,x+j-11,y0,x+j-10,y);
            y0=y;
        }
        cycol134(c,mid-1,15,17);cycol134(c,mid+1,15,17);
        cydot134(c,mid,15);cydot134(c,mid,17);
        u32 *a=c,*p=(u32 *)a[4];
        if(p&&a[1]==128&&a[2]>=54&&a[3]>=2)p[mid*a[3]]&=~0x8000u;
    }else{
        /* Dotted POS target, solid path of the lagging read head. */
        int left=x-7,top=23,base=9;
        cyline134(c,x-10,base,left,base);
        for(int y=11;y<top;y+=2)cydot134(c,left,y);
        for(int i=0;i<18;i+=2)cydot134(c,left+i,top);
        int span=(n*17+63)/127,last=base;
        if(!span){cycol134(c,left,base,top);last=top;}
        for(int j=1;j<=17;j++){
            int a=j>=span?0:256-(256*j)/span;
            int h=(14*a*a*a+8388608)>>24;
            cyline134(c,left+j-1,last,left+j,top-h);last=top-h;
        }
    }
}

static void rail134(void *c,int l,int r){
    for(int i=l+1;i<r;i++){cydot134(c,i,42);cydot134(c,i,50);}
    cycol134(c,l,43,49);cycol134(c,r,43,49);
}
static void top134(void *c,int i,int x,const char *s,int n,int active,int fine){
    if(i==0){
        if(active){label25(c,x,44,s);return;}
        rail134(c,x-10,x+10);
        int a=((fine+128)>>8)-64;
        char t[5];int k=0;
        if(a<0){t[k++]='-';a=-a;}
        if(a>=10)t[k++]='0'+a/10;
        t[k++]='0'+a%10;t[k]=0;
        label25(c,x,44,t);
        for(int j=k-1;j<3;j++){
            cydot134(c,x-4-2*j,44);cydot134(c,x+4+2*j,44);
        }
    }else if(i==1){
        label25(c,x,46,s);
        int w=(n*16+63)/127;
        for(int k=-8;k<8;k++){cydot134(c,x+k,42);if(k+8<w)cydot134(c,x+k,43);}
        cydot134(c,x-9,43);cydot134(c,x+8,43);
    }else if(i==2){
        label25(c,x,46,s);
        cycol134(c,x-9,43,49);cycol134(c,x+9,43,49);
        int mark=(16*n+63)/127-8;
        for(int j=-8;j<=8;j+=2)cydot134(c,x+j,42);
        for(int j=-1;j<=1;j++)cycol134(c,x+mark+j,42,44);
    }else{
        rail134(c,x-10,x+10);
        /* Inverse W, then the one-based index in the native typeface. */
        for(int a=-9;a<=-3;a++){
            int k=a+9;
            int mask=k==0||k==6?127:k==1||k==5?67:k==3?115:125;
            for(int z=0;z<7;z++)if(mask&(1<<z))cydot134(c,x+a,43+z);
        }
        if(n<99)label25(c,x+4,44,s);
        else{
            /* Stock numeric face is 14 px for 128. Use the existing 3x5 face
               and leave one clean pixel on both sides of the number. */
            static const unsigned short num[]={0x7b6f,0x2c97,0x73e7,0x73cf,0x5bc9,0x79cf,0x79ef,0x7252,0x7bef,0x7bcf};
            cycol134(c,x-1,44,48);
            for(int j=1;j<3;j++){
                unsigned bits=num[(unsigned)(s[j]-'0')%10];
                for(int z=0;z<15;z++)if(bits&(1u<<(14-z)))cydot134(c,x-2+4*j+z%3,48-z/3);
            }
        }
    }
}
static void depth134(void *c,int x,int v,int speed,int sync){
    if(speed)v=127-v;
    int end=speed?((sync?((v>>3)*18+7)/15:(v*18+63)/127)-9):
                  (v>=64?(v-61)/7:-(9*(64-v)+32)/64);
    for(int i=-9;i<=9;i++){
        if(speed){
            if(i==-9||i==9)cycol134(c,x+i,7,8);
            else if((i&1)==0)cydot134(c,x+i,7);
        }else if((i>=0&&i<=end)||(i<=0&&i>=end))cycol134(c,x+i,7,9);
        else if((i&1)==0)cydot134(c,x+i,8);
    }
    if(speed){cycol134(c,x+end,7,10);cydot134(c,x+end-1,9);cydot134(c,x+end+1,9);}
}

static void cycle131(void *view,void *c,int page){
    int v[10],fine=0;u8 lock[8]={0};char buf[8][10];
    for(int i=0;i<8;i++){
        int j=page*8+i,word=GET_VALUE(view,cyids[j],&lock[i])&65535;
        if(!i)fine=word;
        v[i]=(word>>8)&127;vstext(15,j,word,buf[i]);
    }
    cy_title134=0;cy_painted134=0;cy_moving134=0;
    v[8]=0;v[9]=0;
    if(page<2){
        if(v[7]>11)v[7]=11;
        if(v[7]==11){
            u8 tmp=0;
            v[8]=(GET_VALUE(view,cyids[11-8*page],&tmp)>>8)&127;
            v[9]=(GET_VALUE(view,cyids[10-8*page],&tmp)>>8)&127;
        }
        speed134(buf[4],v[4],v[7]);
        if(smp_knob_code==4 && FRAMES_NOW-smp_knob_at<1500u)cy_title134=1+v[3];
        plot134(c,page,v);
    }
    if(!cy_painted134)cy_watch134=0;
    extern int smp_func_held,smp_dsp_load(void),smp_skipped_any(void);
    for(int i=0;i<8;i++){
        int x=33+(i&3)*26,y=i<4?(page==2?27:46):0;
        int j=8*page+i;
        
        const char *text=(page==2||i!=7)&&show25(i)?buf[i]:vs_short[2][j];
        if(smp_func_held&&i==3){
            int n=smp_dsp_load();char *p=buf[i];
            if(n<0)n=0;
            if(n>999)n=999;
            if(n>=100)*p++='0'+n/100;
            if(n>=10)*p++='0'+n/10%10;
            *p++='0'+n%10;*p++='%';*p=0;
            text=smp_skipped_any()?"SKIP":buf[i];
        }else if(page==2){
            if(!i){
                int pitch=v[0]+(v[0]>=96);
                if(pitch>=4 && pitch<=124)dr_icon(c,x,y+16,0,0,pitch);
                else{
                    /* Below the bottom of WaveTone's stock scale. */
                    int h=pitch<64?64-pitch:pitch-64;char low[4]={pitch<64?'-':'+','0'+h/10,'0'+h%10,0};
                    bitmap25(c,0x44646fd0,x-10,y+9);
                    label25(c,x,y+14,low);
                }
            }else if(i==1)dr_icon(c,x,y+16,0,15,v[i]);
            else if(i==2)selector44(c,x,y+7,v[i]>=64,1,buf[i]);
            else if(i==3){int w=v[i]>>5;op_wave_icon(c,x,y+16,w<2?1-w:w);}
            else sub134(c,x,i&1,v[i]);
        }
        if(page==2){
            label25(c,x,y,text);
            if(lock[i])invert25(c,x,y,26);
        }else if(i<4){
            if(i==3&&smp_func_held)label25(c,x,44,text);
            else top134(c,i,x,i==3?buf[i]:text,v[i],show25(i),fine);
            if(lock[i])invert25(c,x,41,11);
        }else{
            if(i==7)glyph134(c,v[i]);
            else depth134(c,x,v[i],i==4,v[7]>=5);
            label25(c,x,0,text);
            if(lock[i])invert25(c,x,0,12);
        }
    }
}
/* BUS-only hidden SYN words 33..35. Unmarked sounds retain a single SRC.
   Store both octets as fractions. Commit byte 86 last. */
static inline u32 group138_extra(const volatile u8 *s){
    unsigned a=s[89],b=s[91];
    if(s[86]!=0x47||s[87]!=0x42||s[88]!=0x21||s[90]!=((a+17*b+53)&127))return 0;
    return a|(b<<8);
}
static inline u32 group138_allow(u32 kit,u32 dest,u32 mask){
    u32 m=mask & 65535u & ~(1u<<dest);
    for(unsigned t=0;t<16;t++){
        if(!(m&(1u<<t)))continue;
        u8 n=*(const volatile u8 *)(kit+52+1163*t+222);
        if(n==4 || n==19 || n>21)m&=~(1u<<t);
    }
    return m;
}
static void bus135(void *view,void *c){
    extern u32 group138_view;group138_view=UI_TRACK+1u;
    u8 l=0,r=0;
    int src=GET_VALUE(view,252,&l)&32767,w=GET_VALUE(view,256,&r)&32767;
    char name[8],num[8];vstext(16,0,src,name);vstext(16,1,w,num);
    int wide=(w>>8)*8/127;
    label25(c,33,27,show25(0)?name:"GAIN");
    label25(c,59,27,show25(1)?num:"WID");
    dial25(c,24,34,src>>8,1);
    for(int n=0;n<2;n++){
        int x=59+(n?wide:-wide);
        cycol134(c,x,36,49);
        for(int d=0;d<4 && d<wide;d++){
            int a=x+(n?-d:d);
            cydot134(c,a,36+d);cydot134(c,a,49-d);
        }
    }
    for(int x=50;x<=68;x+=2)cydot134(c,x,42);
    if(l)invert25(c,33,27,26);
    if(r)invert25(c,59,27,26);
    unsigned k=(u32)KIT_POINTER;
    if(k&&UI_TRACK<16){
        int track=(KIT_POINTER+52+1163*UI_TRACK)[84]>>3;
        u32 mask=group138_allow(k,UI_TRACK,(1u<<track)|group138_extra(KIT_POINTER+52+1163*UI_TRACK));
        for(int i=0;i<16;i++){
            int x=78+5*(i&7),y=44-(i>>3)*7;
            for(int h=0;h<4;h++){
                if(mask&(1u<<i))cyline134(c,x,y+h,x+2,y+h);
                else if(h==1)cydot134(c,x+1,y+h);
            }
        }
        label25(c,97,27,"GROUP");
    }
    label25(c,72,10,"YES  EDIT GROUP");
}

static void sp141(void *view,void *c){
    int v[2];u8 lock[2]={0};char buf[10];
    for(int j=0;j<2;j++){
        int x=33+26*j,word=GET_VALUE(view,spids[16+j],&lock[j])&65535;
        v[j]=(word>>8)&127;
        vstext(14,16+j,word,buf);
        label25(c,x,27,show25(j)?buf:vs_short[1][16+j]);
        if(j==0){
            int d=(v[0]-64)*4/63;
            for(int h=-1;h<=1;h++){
                int base=x+h*5;
                for(int y=36;y<=49;y+=3)px(c,base,y);
                int end=h==0?50:h<0?45:42;
                for(int a=0;a<2;a++)column(c,base+d+a,36,end);
            }
            op_line(c,x-10,34,x+10,34);
        }else{
            for(int h=0;h<7;h++){
                int z=(h%3==2)?14-(14*v[1]+63)/127:14;
                column(c,x-9+3*h,36,36+z);
            }
        }
        if(lock[j])invert25(c,x,27,26);
    }
    for(int j=2;j<4;j++)bitmap25(c,0x446452a8,25+26*j,34);
    /* Guide marks stay at the harmonic positions. Filled stems move. */
    for(int k=0;k<8;k++){
        u8 flag=0;
        int h=(GET_VALUE(view,spids[8+k],&flag)>>8)&127;
        int base=31+12*k,d=k?((v[0]-64)*6/63):0,x=base+d;
        if(k==2||k==5)h=(h*(127-v[1])+63)/127;
        for(int y=5;y<=21;y+=3)px(c,base,y);
        if(h)for(int a=-1;a<=1;a++)column(c,x+a,4,4+(h*17+63)/127);
        op_line(c,base-1,1,base+1,1);
    }
    op_line(c,23,3,121,3);
}

static void draw142(void *view,void *c,int kind){
    for(int j=0;j<8;j++){
        u8 lock=0;
        int word=GET_VALUE(view,drids[j],&lock)&65535,v=(word>>8)&127;
        int x=33+26*(j&3),base=j<4?27:0,y=base+16;
        char text[12];vstext(kind,j,word,text);
        label25(c,x,base,show25(j)?text:panel142[kind-17][j]);
        if(!j)dr_icon(c,x,y,0,0,v);
        else if(j==7||(kind==17&&j<=3))dr_icon(c,x,y,0,15,v);
        else if(kind==17&&j==4)dial25(c,x-9,base+7,v,0);
        else if(kind==17){
            static const signed char sine[16]={0,2,4,5,5,5,4,2,0,-2,-4,-5,-5,-5,-4,-2};
            for(int k=0;k<(j==5?1:3);k++){
                int last=y;
                for(int i=0;i<=18;i++){
                    int ph=j==5?(i*(64+v)>>6):i+(k-1)*(v*6/127);
                    int h=y+(j==5?sine[ph&15]:sine[ph&15]/2+(k-1)*(2+v/42));
                    if(i)op_line(c,x+i-10,last,x+i-9,h);
                    last=h;
                }
            }
            if(j==5){op_line(c,x-9,y-7,x+9,y-7);column(c,x-9+18*v/127,y-8,y-6);}
        }else if(j==4||j==5)op_wave_icon(c,x,y,v>>5);
        else if(j==6){
            for(int k=0;k<8;k++){
                int l=x-8+k*2,h=y+(((0xb2>>((k-(v>>4))&7))&1)?4:-3);
                column(c,l,y-6,h);if(k==(v>>4))px(c,l,y+7);
            }
        }else{
            int w=j==3?11:8;
            column(c,x-w,y-7,y+7);column(c,x+w,y-7,y+7);
            op_line(c,x-w,y-7,x+w,y-7);op_line(c,x-w,y+7,x+w,y+7);
            label25(c,x,y-3,text);
        }
        if(lock)invert25(c,x,base,26);
    }
}
void wr_page_draw(void *view, void *canvas)
{
    int page = ((int (*)(void *))method(view, 132))(view);
    int kind = wr_active();
    if(kind==17||kind==18){
        wr_names();draw142(view,canvas,kind);
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);return;
    }
    if(kind==3){
        wr_names();
        label25(canvas,72,31,"WAVE REMOVED");label25(canvas,72,16,"FUNC + SYN");
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);return;
    }
    if(kind==14&&page==2){
        wr_names();sp141(view,canvas);
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
        PAGE_DOTS(view,canvas,3,page,7);return;
    }
    if(kind==16){
        wr_names();bus135(view,canvas);
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
        return;
    }
    if(kind>=2&&kind<=15){
        int dr=kind==9?0:kind>=10?kind-7:kind-6,west=kind>=6,cz=kind==5,ch=kind==4,w=kind>=3;
        if((unsigned)page>=((kind==15||kind==14)?3:kind==12?2:kind==6?4:west?2:cz?5:kind==3?3:w?4:6))page=0;
        wr_names();
        if(kind==15){
            cycle131(view,canvas,page);
            ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
            PAGE_DOTS(view,canvas,3,page,7);return;
        }
        if(kind==12){
            tw_samples111(view,canvas,page);
            ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
            PAGE_DOTS(view,canvas,2,page,7);return;
        }
        char buf[8][10];
        const char *names[8];
        int v[8];
        u8 flag,locks[8]={0};
        int dest=ch&&page==3?chdecode(28,(GET_VALUE(view,chids[28],&flag)>>8)&127):0;
        int metal_type=0;
        if((dr==2||dr==0) && page==1){
            flag=0;
            metal_type=(((GET_VALUE(view,drids[1],&flag)>>8)&127)*3+63)/127;
        }
        int alg=w?0:op_decode(0,GET_VALUE(view,opids[0],&flag));
        for(int i=0;i<8;i++){
            int j=(!w&&!page)?opglobal[i]:page*8+i;
            if((kind==3&&j>=22)){v[i]=0;continue;}
            flag=0;int word=GET_VALUE(view,kind>=7?drids[j]:west?scids[j]:cz?czids[j]:ch?chids[j]:opids[j],&flag);
            locks[i]=flag;
            if(kind>=7){
                if(kind>=13){
                    names[i]=vs_short[kind-13][j];v[i]=(word>>8)&127;
                    vstext(kind,j,word,buf[i]);continue;
                }
                names[i]=(dr==1 && j==5)?snare_f[(v[1]*3+63)/127]:(dr==2 && j==13)?metal_f[metal_type]:drlabels[dr][j];v[i]=(word>>8)&127;
                if(!dr && (j==5||j==14)){
                    int m=j==5?(v[1]*3+63)/127:metal_type;
                    names[i]=(j==5?perc_f:perc_g)[m?m-1:0];
                }
                drtext(dr,j,word,buf[i]);
                continue;
            }
            if(west){
                static const char shortname[][4]={"TUN","WAV","SYM","FLD","BIA","SFT","MIX","LEV","RAT","FIN","WAV","RNG","FM","AM","TIM","MOD","RIS","FAL","CRV","MOD","HLD","RST","DST","DEP","RTE","SLW","BIA","MOD","STP","LNK","DST","DEP"};
                names[i]=shortname[j];v[i]=scdecode(j,word);
                sctext(j,word,buf[i]);continue;
            }
            if(cz){
                static const char shortname[][5]={"W.A","W.B","LIN","MOD","TUN","INT","DET","XMOD","D.A","D.B","L.A","L.B","K.A","K.B","S.A","S.B"};
                v[i]=czdecode(j,(word>>8)&127);names[i]=j<16?shortname[j]:czlabels[j];
                cztext(j,v[i],buf[i]);continue;
            }
            if(ch){
                static const char shortname[][4]={
                 "TN1","DT1","PW1","LV1","TN2","DT2","PW2","LV2",
                 "WAV","TUN","LEV","PWM","REG","CLK","DEC","NOI",
                 "IN1","IN2","IN3","LEN","RAT","DIR","VIB","SPD",
                 "S1","S2","S3","S4","DST","SPD","MOD","DEP"};
                names[i]=shortname[j];v[i]=chdecode(j,(word>>8)&127);
                chtext(j,v[i],dest,buf[i]);continue;
            }
            
            v[i]=page==5?(word>>8)&127:op_decode(j,word);
            names[i]=oplabel[j];
            op_text(j,v[i],v[0],buf[i]);
        }
        if(kind==6&&page>=2)motion45(canvas,page,v);
        if(ch&&page>=2)chplot(canvas,page,v);
        if(!w && page>0 && page<5){
            static const char *const envnames[]={"MOD","FRQ","FIN","LEV","DLY","ATK","DEC","END"};
            for(int i=0;i<8;i++)names[i]=envnames[i];
            if(v[0])names[1]="Hz";
            ade25(canvas,v);
        }
        static const char *const gl[]={"ALG","FBO","FBK","DTN","PHS","AMT","TIM","ENV"};
        static const char *const wl[]={"W.A","W.B","W.C","W.D","F.A","F.B","F.C","F.D"};
        if(!w && (page==0 || page==5))for(int i=0;i<8;i++)names[i]=page?wl[i]:gl[i];
        extern int smp_func_held, smp_dsp_load(void), smp_skipped_any(void);
        if(!w&&!page)route25(canvas,alg,v[1],v[2]);
        int meter=smp_func_held?((w||!page)?3:0):-1;
        if(kind>=7 && dr<=2 && page==1)dr_band63(canvas,v[2],v[3],meter==3);
        if(smp_func_held){
            int load=smp_dsp_load();

            names[meter]=smp_skipped_any()?"SKIP":"CPU";
            char *p=buf[meter];
            if(load<0){*p++='-';*p++='-';}
            else{
                if(load>999)load=999;
                if(load>=100)*p++='0'+load/100;
                if(load>=10)*p++='0'+load/10%10;
                *p++='0'+load%10;*p++='%';
            }
            *p=0;
        }
        for(int i=0;i<8;i++){
            int x=24+26*(i&3),y=i<4?27:0,j=8*page+i;
            if(kind>=7){
                int cx=x+9;
                if(i==meter)label25(canvas,cx,y+13,buf[i]);
                else if((kind==14&&j==6)||(dr==3&&j==11)||(dr==2&&j==14))inh119(canvas,cx,y,v[i]);
                else if(kind>=13){
                    if(!j)dr_icon(canvas,cx,y+16,0,0,v[i]);
                    else if(kind==13){
                        if(j==1)vxy119(canvas,v[1],v[2]);
                        /* CZ DET is bipolar. VECTOR starts at the neutral frame. */
                        else if(j==3)sprite57(canvas,cx,y+16,7,60+(v[i]*60+63)/127);
                        else if(j>=4&&j<8)wave119(canvas,cx,y+15,v[i]);
                        else if(j>=8&&j<12)interval119(canvas,cx,v[i],buf[i]);
                        else if(j>=12)dr_icon(canvas,cx,y+16,0,15,v[i]);
                    }else if(j==1)spec119(canvas,view,v,meter==3);
                    else if(j==4||j==5)spec40(canvas,cx,y+16,8-j,v[i]); /* WAVE ODD, TLT */

                    else if(j==7)dr_icon(canvas,cx,y+16,0,15,v[i]);
                    else if(j>=8)partial119(canvas,cx,y,v[i]);
                }
                else if(j==7 && dr!=3)sprite57(canvas,cx,y+16,dr==4?0:dr+1,v[i]);
                else if(dr==3 && j==14)sprite57(canvas,cx,y+16,9,v[i]);
                else if(dr==4){
                    if(j==8)ratio44(canvas,cx,y+7,0,buf[i]);
                    else if(j==1){
                        int last=0;
                        for(int t=0;t<=18;t++){
                            int q=t<9?t:t-9,a=q*(9-q),b=(a*6+10)/20;
                            int h=(b*(127-v[i])+(t==18?0:6)*v[i]+63)/127;
                            if(t>=9)h=-h;
                            if(t)op_line(canvas,cx+t-10,y+16+last,cx+t-9,y+16+h);
                            last=h;
                        }
                    }
                    else if(j==6||j==14)dial25(canvas,x,y+7,v[i],1);
                    else if(j==2||j==12||j==5||j==9){
                        /* FM DRUM SDEP, HOLD (reserve the musical-note endpoint), WaveTone dial. */
                        u32 fn=j==5?0x400c0a58u:j==9?0x400c0822u:0x400bc836u;
                        int z=j==5?(v[i]*126+63)/127:v[i];
                        ((void(*)(int,int,void*,int,int,int))fn)(0,z<<8,canvas,x,y+8,0);
                    }
                    else if(j==11)dr_click61(canvas,cx,y+16,v[i]);
                    else dr_icon(canvas,cx,y+16,0,!j?0:2,v[i]);
                }

                else if(dr==3){
                    if(j==1)selector44(canvas,cx,y+7,v[i]>=64,1,buf[i]);
                    else if(j==0||j==15||j==14||j==6||j==3||j==13)
                        dr_icon(canvas,cx,y+16,0,j==6?2:j==3||j==13?8:j,v[i]);
                    else if(j==4||j==5||j==10)dr_icon(canvas,cx,y+16,0,j==4||j==10?5:6,v[i]);
                    else dial25(canvas,x,y+7,v[i],j==8);
                }
                else if(j==10||j==11){ /* Shared graph already drawn before p-lock inversion. */ }
                else if(!dr && j==14)dial25(canvas,x,y+7,v[i],0);
                else if(j==1)dr_type61(canvas,cx,y+16,buf[i]);
                else if(dr<2 && j==12)dr_click61(canvas,cx,y+16,v[i]);
                else if(dr==1 && j==14)dr_snap61(canvas,cx,y+16,v[i]);
                else if(j==3||j==5||j==6||(dr==2&&j>=12&&j<=13)){
                    /* Same pitch-depth and round controls as KICK PENV and CTUN. */
                    u32 fn=j==3?0x400bc836u:0x400c0822u;
                    ((void(*)(int,int,void*,int,int,int))fn)(0,v[i]<<8,canvas,x,y+8,0);
                }
                else dr_icon(canvas,cx,y+16,dr,j==12?8:j,v[i]);
                int interval=kind==13&&page&&i<4;
                int shared=!page&&i>=1&&((kind==13&&i<=2)||(kind==14&&i<=3&&i!=meter));
                label25(canvas,cx,y,(i!=meter&&!interval&&show25(i))?buf[i]:names[i]);
                if(locks[i])invert25(canvas,cx,y,shared?7:26);
                continue;
            }
            if(w&&(!ch||page<2)){
                int cx=x+9;
                if(kind==6&&page>=2){
                    if(i==meter)label25(canvas,cx,y+13,buf[i]);
                    else if(i==3)selector44(canvas,cx,y+7,v[i],page==2?3:4,buf[i]);
                    else if(i==4)dial25(canvas,x,y+7,v[i],0);
                    else if(i==5)selector44(canvas,cx,y+7,v[i],1,buf[i]);
                    else if(i==6)ratio44(canvas,cx,y+7,0,buf[i]);
                    else if(i==7)dial25(canvas,x,y+7,v[i],1);
                    label25(canvas,cx,y,(i!=meter&&show25(i))?buf[i]:names[i]);
                    if(locks[i])invert25(canvas,cx,y,i<3?7:26);
                    continue;
                }
                if(kind==3&&j>=22){
                    bitmap25(canvas,0x446452a8,x+1,y+7);
                    continue;
                }
                if(i==meter)label25(canvas,cx,y+13,buf[i]);
                else if(kind==3&&j==10)sprite57(canvas,cx,y+16,5,v[i]);
                else if(cz&&j==6)sprite57(canvas,cx,y+16,7,v[i]);
                else if(west&&j==5)sprite57(canvas,cx,y+16,8,v[i]);
                else if(cz&&(j==2||j==3))selector44(canvas,cx,y+7,v[i],j==2?3:2,buf[i]);
                else if(west&&j==8)ratio44(canvas,cx,y+7,0,buf[i]);
                else syn40(canvas,view,cx,y+16,kind,j,v);
                int interval=kind==13&&page&&i<4;
                int shared=!page&&i>=1&&((kind==13&&i<=2)||(kind==14&&i<=3&&i!=meter));
                label25(canvas,cx,y,(i!=meter&&!interval&&show25(i))?buf[i]:names[i]);
                if(locks[i])invert25(canvas,cx,y,shared?7:26);
                continue;
            }
            int graph=(w||!page)?i<4:(page>0&&page<5&&i>=4);
            int value=v[i],bip=0,mode=0,choice=0;
            if(cz){
                mode=j==12||j==13;
                bip=j>=4&&j<=6;
                if(bip||j>=16)value=(value*127+cztop[j]/2)/cztop[j];
                choice=j==14||j==15;
            }else if(ch){
                mode=j==12;
                choice=j==21||(j>=28&&j<=30);
                bip=chpitch(j,dest);
            }else if(w){
                if(j==15)value=(value+6450)/100;
                bip=j==4||j==15;
            }else{
                if(!page)j=opglobal[i];
                mode=j>=8&&j<40&&!i;
                choice=j==2||j==3||j==7|| (mode==0&&page>0&&page<5&&i==1);
                bip=j==4||(j>=8&&j<40&&i==2);
            }
            /* On a graph use C/D for diagnostics. Else use one icon + caption. */
            const char *caption=show25(i)&&(!choice||graph)?buf[i]:names[i];
            if(graph&&meter==3&&i==2)caption=names[3];
            if(i==meter)caption=graph?buf[i]:names[i];
            label25(canvas,x+9,y,caption);
            if(!graph){
                if(i==meter)label25(canvas,x+9,y+13,buf[i]);
                else if(!w&&!page&&j==5)sprite57(canvas,x+9,y+16,4,value);
                else if(ch&&j==22)sprite57(canvas,x+9,y+16,6,value);
                else if(!w&&!page&&(j==3||j==7))selector44(canvas,x+9,y+7,value,j==3?4:2,buf[i]);
                else if(!w&&page>0&&page<5&&i==1)ratio44(canvas,x+9,y+7,page,buf[i]);
                else if(!w&&page>0&&page<5&&i==3)dr_icon(canvas,x+9,y+16,0,15,value);
                else if(mode)switch25(canvas,x,y+7,value);

                else if(!w&&page==5&&i<4)op_wave_icon(canvas,x+9,y+16,value);
                else if(!w&&page==5)layer_filter121(canvas,x+9,y,value);
                else if(choice){
                    label25(canvas,x+9,y+13,buf[i]);
                }else dial25(canvas,x,y+7,value,bip);
            }
            if(locks[i])invert25(canvas,x+9,y,graph?7:26);
        }
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
        PAGE_DOTS(view,canvas,(kind==15||kind==14)?3:kind==12?2:kind==6?4:west?2:cz?5:kind==3?3:w?4:6,page,7);
        return;
    }
    return;
}

/* Read the file list in place. Never borrow a pointer into the audio payload.
 * Volatile byte reads also handle the word-aligned (not long-aligned) table. */
#define TW110_SECTION __attribute__((noinline))
#define TW110_U32(x) (*(volatile u32 *)(x))
#define TW110_TEXT(c,x,y,s) TEXT(c,0x44507ee0u,x,y,0,"%s",s)
TW110_SECTION int name110(int n,char *s){
    unsigned slot=(unsigned)n-1;
    if(slot>=64){s[0]=0;return 0;}
    const volatile u8 *f=(const volatile u8 *)0x4689c396u+slot*76;
    const volatile u32 *rev=(const volatile u32 *)0x46872ddcu+slot;
    u32 stamp=*rev,state=TW110_U32(0x468830fcu);
    const char *msg=0;
    int len=0;
    if(state==0)msg="BANK OFF";
    else if(state==4)msg="BANK ERROR";
    else if(TW110_U32(0x468830f8u))msg="UPDATING";
    else if(!(f[4]|f[5]|f[6]|f[7]))msg=state==1?"LOADING":"- EMPTY -";
    else if(!((volatile u32 *)0x46872ee4u)[slot])msg="LOADING";
    else{
        for(int j=0;j<63;j++){
            int a=f[j+12];
            if(!a)break;
            if(a>=128){
                int b=j<62?f[j+13]:0;
                if((a==208||a==209)&&b>=128&&b<192){
                    int ch=(a-208)*64+b-144;
                    a=(ch==-15||ch==65)?160:(unsigned)ch<64?128+(ch&31):'?';
                    j++;
                }else{
                    while(j<62&&(f[13+j]&192)==128)j++;
                    a='?';
                }
            }
            s[len++]=a>=32&&a!=127?a:'?';
        }
        if(!len)msg="UNTITLED";
        if(*rev!=stamp||TW110_U32(0x468830f8u))msg="UPDATING";
    }
    if(msg){len=0;while(*msg)s[len++]=*msg++;}
    s[len]=0;return len;
}
    static const u8 advance[]={3,2,4,6,6,4,4,2,3,3,4,4,3,4,2,4,4,4,4,4,4,4,4,4,4,4,2,3,4,4,4,4,6,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,3,4,3,4,4,3,4,4,4,4,4,3,4,4,2,3,4,2,4,4,4,4,4,4,4,3,4,4,4,4,4,4,4,2,4,5};

static int textwidth111(u8 ch){
    return ch>=128?6:ch>=32?advance[ch-32]:4;
}
static int fit111(const char *s,int len,int w){
    int j=0;
    while(j<len && j<36){
        w-=textwidth111((u8)s[j]);
        if(w<0)break;
        j++;
    }
    return j;
}
TW110_SECTION void line111(void *c,int x,int y,const char *s,int len,int w){
    /* Up to 36 narrow glyphs, two dots, four trailing glyphs and NUL. */
    char str[36+2+4+1];
    int j=fit111(s,len,w);
    if(j<len){
        j=fit111(s,len-4,w-28);
        for(int i=0;i<j;i++)str[i]=s[i];
        str[j++]='.';str[j++]='.';
        for(int i=4;i>0;i--)str[j++]=s[len-i];
    }else for(int i=0;i<j;i++)str[i]=s[i];
    /* Native face has no Cyrillic. Reserve a 6px cell for each
       custom glyph, draw only bounded 5x5 dots in it, never pass UTF-8. */
    static const u8 ru[][5]={
       {14,17,31,17,17},{31,16,30,17,30},{30,17,30,17,30},{31,16,16,16,16},
       {6,10,10,31,17},{31,16,30,16,31},{21,21,14,21,21},{30,1,14,1,30},
       {17,19,21,25,17},{10,4,19,21,25},{17,18,28,18,17},{7,9,9,9,17},
       {17,27,21,17,17},{17,17,31,17,17},{14,17,17,17,14},{31,17,17,17,17},
       {30,17,30,16,16},{15,16,16,16,15},{31,4,4,4,4},{17,17,15,1,14},
       {4,14,21,14,4},{17,10,4,10,17},{18,18,18,31,1},{17,17,15,1,1},
       {21,21,21,21,31},{21,21,21,31,1},{24,8,14,9,14},{17,17,29,21,29},
       {16,16,30,17,30},{30,1,15,1,30},{18,21,29,21,18},{15,17,15,9,17},
       {10,31,16,30,31}
    };
    /* Measured advances for ASCII 32..126 in the OS 1.11 face.
       Keep each native text call bounded and split at custom glyphs. */
    str[j]=0;

    for(int i=0;i<j;){
        if((u8)str[i]>=128){
            int index=(u8)str[i++]-128;
            if(index<=32)for(int row=0;row<5;row++)for(int col=0;col<5;col++)
                if(ru[index][row]&(16>>col))px(c,x+col,y+4-row);
            x+=6;
        }else{
            int pos=x,first=i;
            while(i<j&&i-first<14&&(u8)str[i]<128){
                unsigned a=(u8)str[i++]-32u;
                x+=a<95?advance[a]:4;
            }
            char save=str[i];str[i]=0;
            TW110_TEXT(c,pos,y,str+first);
            str[i]=save;
        }
    }
}

static void highlight111(void *c,int x,int y,int w,int h){
    u32 *a=c,*p=(u32 *)a[4];
    if(!p||a[1]!=128||a[2]!=64||a[3]!=2)return;
    for(int k=x;k<x+w;k++)
        for(int z=y;z<y+h;z++)p[k*2+(z>>5)]^=0x80000000u>>(z&31);
}
extern int smp_func_held, smp_dsp_load(void), smp_skipped_any(void);
/* Page 1 has two identical two-encoder sample selectors. Direction and
   slot are projections of the original signed SMP word, including locks. */
/* The text area is wider only above the numeric fields.  Keep the
   smallest native type and the measured glyph advances. */
#define TW_WIDTH 56
#define TW_LEFT 43
#define TW_NOW (*(volatile u32 *)0x4058e8d4u)
typedef struct {u32 start; u32 key; u32 due; int more;} tw_caption;
static tw_caption captions[2] __attribute__((section(".data")))={{0}};
static int sep112(u8 c){return c==' '||c=='-'||c=='_'||c=='.';}
static void centered112(void *c,const char *s,int length,int y){
    while(length>1&&*s==' '){s++;length--;}
    while(length>1&&s[length-1]==' ')length--;
    int width=0;
    for(int k=0;k<length;k++)width+=textwidth111((u8)s[k]);
    line111(c,TW_LEFT+(TW_WIDTH-width)/2,y,s,length,TW_WIDTH);
}
static void caption112(void *c,int i,int n,int y,const char *s,int len){
    tw_caption *st=&captions[i];
    u32 now=TW_NOW,hash=n;
    for(int j=0;j<len;j++)hash=hash*33u+(u8)s[j];
    if(st->key!=hash){st->key=hash;st->start=now;}
    st->more=0;
    int first=fit111(s,len,TW_WIDTH);
    if(first==len){
        centered112(c,s,len,y+17);
        op_line(c,47,y+12,94,y+12);
        return;
    }
    /* Fit whole words if possible. Otherwise fall back to splitting a
       single long token. Extra-long names rotate in stable two-line panes. */
    int at=0,second=0;
    u32 interval=(now-st->start)/2304u;
    for(int pane=0;pane<6;pane++){
        int left=len-at;
        first=fit111(s+at,left,TW_WIDTH);
        second=fit111(s+at+first,left-first,TW_WIDTH);
        if(first<left){
            int multiple=first+second<left, best=first, cost=500;
            for(int j=first;j>0;j--){
                if(!sep112(s[at+j-1])&&s[at+j]!=' ')continue;
                int rest=fit111(s+at+j,left-j,TW_WIDTH);
                if(!multiple&&j+rest<left)continue;
                if(multiple&&j<first-3)continue;
                int diff=multiple?first-j:2*j-left;
                if(diff<0)diff=-diff;
                if(diff<cost){cost=diff;best=j;}
            }
            first=best;second=fit111(s+at+first,left-first,TW_WIDTH);
            if(first+second<left){
                for(int j=second;j>second-4&&j>1;j--)
                    if(sep112(s[at+first+j-1])||s[at+first+j]==' '){second=j;break;}
            }
        }
        if(first+second<left||pane){
            st->more=1;st->due=now+2304u-(now-st->start)%2304u;
        }
        if(pane==0&&first+second==left)break;
        if(!interval)break;
        if(first+second==left){st->start=now;st->due=now+2304u;at=0;
            first=fit111(s,len,TW_WIDTH);second=fit111(s+first,len-first,TW_WIDTH);
            break;}
        at+=first+second;interval--;
    }
    centered112(c,s+at,first,y+20);
    if(second)centered112(c,s+at+first,second,y+12);
}
static int name_tick112(void){
    u32 now=TW_NOW;int dirty=0;
    for(int i=0;i<2;i++)if(captions[i].more&&(int)(now-captions[i].due)>=0){
        captions[i].more=0;dirty=1;
    }
    return dirty;
}
static void selector111(void *c,int i,int z,int lock){
    int y=i?0:27,n=z>=64?z-63:64-z,d=z>=64?1:-1;
    char key[64],num[3]={'0'+n/10,'0'+n%10,0};
    int len=name110(n,key);
    caption112(c,i,n,y,key,len);
    label25(c,58,y+2,num);
    op_line(c,49,y,67,y);op_line(c,49,y+9,67,y+9);
    op_line(c,49,y,49,y+9);op_line(c,67,y,67,y+9);
    if(show25(i*4+2))label25(c,84,y+2,d>0?"FWD":"REV");
    else{
        op_line(c,77,y+5,91,y+5);
        for(int k=1;k<=3;k++){
            px(c,84+d*(7-k),y+5+k);px(c,84+d*(7-k),y+5-k);
        }
    }
    if(lock)highlight111(c,42,y,58,26);
}
static void cell111(void *view,void *c,int k,int j){
    int x=24+26*(k&3),y=k<4?27:0;
    int first=j==0||j==3||j==4||j==6;
    if(first)x=(k&3)?103:21;
    int cx=x+9;
    u8 lock=0;
    int word=GET_VALUE(view,drids[j],&lock),z=(word>>8)&127;
    char text[10];
    twtext(j,word,text);
    if(j==0||j==4)dr_icon(c,cx,y+16,0,0,z);
    else if(j==3)dr_icon(c,cx,y+16,0,2,z);
    else if(j==8||j==9)dial25(c,x,y+7,z,0);
    else if(j==10)selector44(c,cx,y+7,(z+32)>>6,2,text);
    else if(j==11)ratio44(c,cx,y+7,0,text);
    else if(j==7)switch25(c,x,y+7,z>=64);
    else if(j==2)layer_filter121(c,cx,y,z);
    else dial25(c,x,y+7,z,1);
    label25(c,cx,y,show25(k)&&j!=10&&j!=11?text:twshort[j]);
    if(lock){if(first)highlight111(c,cx-11,y,23,26);else invert25(c,cx,y,26);}
}
static void meter111(void *c){
    int load=smp_dsp_load();
    char num[6],*q=num;
    if(load<0){*q++='-';*q++='-';}
    else{
        if(load>999)load=999;
        if(load>=100)*q++='0'+load/100;
        if(load>=10)*q++='0'+load/10%10;
        *q++='0'+load%10;*q++='%';
    }
    *q=0;
    label25(c,111,40,num);label25(c,111,27,smp_skipped_any()?"SKIP":"CPU");
}
TW110_SECTION void tw_samples111(void *view,void *c,int page){
    if(page){
        captions[0].more=captions[1].more=0;
        cell111(view,c,0,8);
        if(smp_func_held)meter111(c);else cell111(view,c,3,2);
        cell111(view,c,4,10);
        cell111(view,c,5,11);
        cell111(view,c,6,9);
        cell111(view,c,7,7);
        for(int i=1;i<3;i++){
            if(i==3&&smp_func_held)meter111(c);
            else bitmap25(c,0x446452a8,25+26*(i&3),i<4?34:7);
        }
        return;
    }
    for(int i=0;i<2;i++){
        u8 flag=0;
        int z=(GET_VALUE(view,drids[1+i*4],&flag)>>8)&127;
        selector111(c,i,z,flag);
        cell111(view,c,i*4,i*4);
        if(!i&&smp_func_held)meter111(c);
        else cell111(view,c,i*4+3,i?6:3);
    }
}


/* Paint the name only after drawing this CYCLE page, never in the shared
   8-byte parameter formatter. Keep pattern ID, status overlays and guards. */
static void banner134(void *c){
    int id=cy_title134;
    if(!id||id>128||!c)return;
    u32 *a=c,*p=(u32 *)a[4];
    if(!p||a[1]!=128||a[2]!=64||a[3]!=2)return;
    const volatile u8 *f=(const volatile u8 *)(0x468a0000u+72u*(id-1));
    const volatile u8 *name=f+20;
    char s[54];int len=0;
    if(*(const volatile u32 *)f){
        for(int j=0;j<51;j++){
            int x=name[j];
            if(!x)break;
            if(x>=128){
                int b=j<50?name[j+1]:0;
                if((x==208||x==209)&&b>=128&&b<192){
                    int n=(x-208)*64+b-144;
                    x=(n==-15||n==65)?160:(unsigned)n<64?128+(n&31):'?';
                    j++;
                }else{
                    while(j<50&&(name[j+1]&192)==128)j++;
                    x='?';
                }
            }
            s[len++]=x>=32&&x!=127?x:'?';
        }
    }
    if(!len)for(int j=0;j<5;j++)s[len++]="EMPTY"[j];
    s[len]=0;
    for(int x=19;x<128;x++)p[2*x+1]&=~1023u;
    line111(c,21,56,s,len,104);
    for(int x=19;x<127;x++)p[2*x+1]^=0x3feu;
}
