/* Volatile live overlay. No setters, lock IDs, project sectors or macro list. */
typedef unsigned int u32;
typedef unsigned short u16;
typedef unsigned char u8;
#define PF_DATA __attribute__((section(".data.live77"),aligned(4)))
typedef struct {
    u32 page, tracks, held[2];
    int last;
    int v[8];
} Panel;
volatile Panel live77 PF_DATA = {0,65535,{0,0},-1,{0,0,0,0,0,0,0,4}};
extern int smp_overlay_dirty, smp_func_held, smp_question_up(void);
/* Kept outside the panel shared with the control-frame producer. */
#define PERF_NOW (*(volatile u32 *)0x4058e8d4u)
static u32 last_turn PF_DATA = 0;
static const char *const names[8]={"FILT","TAIL","DUB","WASH","BRK","DROP","FREZ","FTIM"};
static const char *const times89[]={"1/4","1/4T","1/8","1/8T","1/16","1/16T","1/32","1/32T","1/64","1/128","AUTO"};
static int bipolar(int k){return k==0 || k==1;}
static void reset(void){
    for(int k=0;k<7;k++)live77.v[k]=0;
    live77.v[7]=4;
    live77.last=-1;
}
static void page(int n){
    live77.last=-1;
    if(n==0){live77.page=0;reset();}
    else live77.page=n;
    smp_overlay_dirty=1;
}
static int turn(int k,int delta){
    if(live77.page==1 && (u32)k<8){
        int step=delta<0?-delta:delta;
        /* Preserve the first three counts. Each count above three adds
           two units. No jump in gain at an entire packet boundary. */
        int inc=step+(step>3?step-3:0);
        int n=live77.v[k]+(delta<0?-inc:inc);
        int lo=bipolar(k)?-63:0,hi=bipolar(k)?63:127;
        if(k==7){
            hi=10;
            n=live77.v[7]+(delta>0)-(delta<0);
        }
        if(smp_func_held)n=k==7?4:0;
        /* One stereo history. Release the old reader before taking it. */
        if(n>0 && k==4)live77.v[6]=0;
        if(n>0 && k==6)live77.v[4]=0;
        live77.v[k]=n<lo?lo:n>hi?hi:n;
        last_turn=PERF_NOW;
        live77.last=k;
        smp_overlay_dirty=1;
    }
    return 1;
}
/* Called by the OS 1.11 VOICE case, after its release and FUNC tests.
   No second toggle in the input queue. A plain VOICE release switches
   tabs only inside PERF. Key 49 belongs to LEVEL. */
void live77_combo(void){
    page(live77.page?0:1);
}
int live77_event(u8 *it,u32 key){
    u32 type=it[0];
    if(type==1){
        if(!live77.page || key<1 || key>8 || smp_question_up())return 0;
        return turn(key-1,(signed char)it[8]);
    }
    if(type || key>63)return 0;
    if(key==50){
        if(!live77.page || !(it[11]&16) || (it[11]&2) || smp_question_up())return 0;
        page(3-live77.page);
        return 1;
    }
    u32 flags=it[11],bit=1u<<(key&31),idx=key>>5;
    int func=smp_func_held||(flags&2);
    /* Match key up to the consumer of key down, even after changing screens. */
    if(live77.held[idx]&bit){
        if(!(flags&1)||(flags&16))live77.held[idx]&=~bit;
        return 1;
    }
    if(!(flags&1)||(flags&24)||key==17)return 0;
    if(!live77.page || smp_question_up())return 0;
    if(key==11||key==14)page(3-live77.page);
    else if(key==13||key==15){ /* keep the view underneath stationary */ }
    else if(key==10||key==12){
        if(live77.page==2){
            live77.tracks=key==12?0:func?live77.tracks^65535:65535;
        }else if(key==12)reset();
        else page(2);
    }else if(key>=25 && key<=40){
        if(live77.page!=2)return 0; /* play trigs normally on page one */
        live77.tracks^=1u<<(key-25);
    }else if(key>=41 && key<=48){
        if(func)turn(key-41,0);
    }else{
        /* No hidden wet signal after leaving the overlay. Transport is live. */
        if((key>=1&&key<=9)||key==18||key==23||key==24)page(0);
        return 0;
    }
    live77.held[idx]|=bit;
    smp_overlay_dirty=1;
    return 1;
}

#define TEXT ((void (*)(void *,u32,int,int,int,const char *,...))0x4011545Cu)
#define LABEL(c,x,y,fmt,arg) ((void (*)(void *,u32,int,int,int,int,const char *,const char *,...))0x40115668u)(c,0x40291760u,x,y,1,0,0,fmt,arg)
/* The stock LED composer clears claims, then walks its views. First claim
   wins. Reserve just 26..41 while on the track page, using the palette of
   OS 1.11 Control All. Never change its stored mask. */
#define LED_MGR ((u32 (*)(void))0x4018aabcu)
#define LED_SET ((void (*)(u32,u32,u32,u32))0x4002c318u)
#define LED_WALK ((void (*)(void *))0x4011d3b2u)
#define LED_DIRTY ((void (*)(void *))0x4011d314u)
static u32 last_lights PF_DATA = 0;
static u32 lights(void){
    return live77.page==2?0x10000u|live77.tracks:0;
}
void live79_poll(void *screen){
    /* One extra redraw when the name expires. Unsigned subtraction
       keeps the timeout correct across the frame-counter wrap. */
    if(live77.page==1 && live77.last>=0 && PERF_NOW-last_turn>=1575u){
        live77.last=-1;
        smp_overlay_dirty=1;
    }
    u32 sig=lights();
    if(sig!=last_lights){
        last_lights=sig;
        LED_DIRTY(screen);
    }
}
void live79_led(void *screen){
    u32 sig=lights();
    if(sig){
        u32 lm=LED_MGR();
        if(lm)for(int i=0;i<16;i++)
            LED_SET(lm,26+i,2,sig&(1u<<i)?129:115);
    }
    LED_WALK(screen);
}

/* Native 1.11 rounded fill/outline, fonts and title offsets from the
   Control All track selector. Negative ink inverts the glyphs inside. */
#define FILLED ((void (*)(void *,int,int,int,int,int))0x40114954u)
#define OUTLINE ((void (*)(void *,int,int,int,int,int))0x40114626u)
#define RECT ((void (*)(void *,int,int,int,int,int))0x40114842u)
#define FONT 0x44507ef8u
#define DIGIT 0x44507ee0u
static void track_page(void *c){
    TEXT(c,FONT,64,45,2,"SELECT AFFECTED TRACKS:");
    u32 tracks=live77.tracks;
    for(int i=0;i<16;i++){
        int x=5+15*(i&7), y=30-16*(i>>3);
        TEXT(c,DIGIT,x+6,y+4,2,"%d",i+1);
        if(tracks&(1u<<i))FILLED(c,x,y,x+12,y+12,-1);
        else OUTLINE(c,x,y,x+12,y+12,1);
    }
    TEXT(c,FONT,38,0,0,"TRG 1-16");
    for(int x=74;x<86;x+=3){
        RECT(c,x,0,x+1,1,1);
        RECT(c,x,3,x+1,4,1);
    }
}
/* Display coordinates are top down here. Each column has a lower and upper
   word in the native 1-bit canvas, with top row in bit 0 of word 1. */
static inline u32 *column(u32 *p,int x){
    p+=2*x;
    __asm__ volatile("" : "+a"(p));
    return p;
}
static void pixel(u32 *bits,int x,int y){
    column(bits,x)[1-(y>>5)]|=1u<<(y&31);
}
#define PRINT(c,font,x,y,align,fmt,arg) ((void (*)(void *,u32,int,int,int,int,const char *,const char *,...))0x40115668u)(c,font,x,y,align,0,0,fmt,arg)
#define SMALL 0x40290174u
#define LARGE 0x4028c824u
/* OS 1.11 pattern name. View +516 holds 0x44507eb0, whose font is
   0x4028fa9c. The stock header uses x=18 and y=64-font height (10). */
#define PATTERN_NAME_FONT 0x4028fa9cu
#define POPUP 0x40290890u
#define LIVE_KIT (*(const u8 *volatile *)0x800052a0u)
static const char *const titles[8]={"DJ Filter","Amp Tail","Delay Send","Reverb Send","Master Brake","Drop Density","Freeze Density","Freeze Time"};
static void heading(void *c,u32 *bits,int tab,int active){
    /* Use the kit / sequence relationship already used by the OS 1.11
       project scanner. Avoid dereferencing either pointer to identify the slot. */
    u32 pat=*(volatile u32 *)0x42c5a9a0u,kit=(u32)LIVE_KIT;
    u32 offset=0xef3700u-(kit-pat), index=offset/98557u;
    char slot[]="---";
    if(kit && pat && index<128 && index*98557u==offset){
        int n=(index&15)+1;
        slot[0]='A'+(index>>4);
        slot[1]='0'+(n>9);
        slot[2]='0'+(n>9?n-10:n);
    }
    PRINT(c,SMALL,7,56,1,"%s",slot);
    FILLED(c,0,54,14,63,-1);
    if(active>=0){
        if(active==7 && (u32)live77.v[7]<10){
            static const u8 rate[]={2,3,4,6,8,12,16,24,32,64};
            u32 bpm=((volatile u16 *)0x80005e60u)[108];
            if(bpm<1200 || bpm>48000)bpm=14400;
            u32 div=bpm*rate[live77.v[7]];
            u32 ms=(14400000u+div/2)/div;
            if(ms>1364)ms=1364; /* 65472 samples at 48 kHz */
            PRINT(c,POPUP,19,56,0,"Freeze Time %dms",ms);
        }else PRINT(c,POPUP,19,56,0,"%s",titles[active]);
        FILLED(c,17,54,127,63,-1);
    }else{
        PRINT(c,PATTERN_NAME_FONT,18,54,0,"%s",tab==2?"TRACKS":"PERFORM");
        u32 tenth=((volatile u16 *)0x80005e60u)[108]/12u;
        char tempo[6];
        int i=0;
        if(tenth>=1000)tempo[i++]='0'+tenth/1000;
        tempo[i++]='0'+(tenth/100)%10;
        tempo[i++]='0'+(tenth/10)%10;
        tempo[i++]='.';
        tempo[i++]='0'+tenth%10;
        tempo[i]=0;
        PRINT(c,SMALL,117,56,1,"%s",tempo);
        for(int x=92;x<98;x++)column(bits,x)[1]|=0xa8u;
        static const u8 icon[]={192,176,136,164,152,228};
        for(int x=0;x<6;x++)column(bits,101+x)[1]|=icon[x];
        FILLED(c,90,54,127,63,-1);
    }
    for(int i=0;i<2;i++){
        int y=30+7*i;
        if(tab==i+1)RECT(c,125,62-y,127,64-y,1);
        else pixel(bits,126,y);
    }
}
static void sidebar(void *c,u32 *bits){
    u32 track=*(volatile u8 *)0x42431a6cu;
    const u8 *kit=LIVE_KIT;
    int level=0;
    OUTLINE(c,0,27,14,50,1);
    if(track<16){
        if(kit)level=kit[20+2*track]&127;
        PRINT(c,LARGE,7,31,1,"%d",track+1);
    }
    PRINT(c,SMALL,7,43,1,"%s","SYN");
    for(int y=40;y<=56;y+=4){
        pixel(bits,0,y);pixel(bits,1,y);pixel(bits,13,y);pixel(bits,14,y);
    }
    OUTLINE(c,4,7,10,23,1);
    /* y=42..54 only, one empty pixel inside each end of the frame. */
    int h=(level*13+63)/127;
    if(h)RECT(c,6,9,8,8+h,1);
    LABEL(c,7,0,"%s","LEV");
}
static void glyph(u32 *bits,int k,int x,int v){
    int q=v+(bipolar(k)?63:0);
    if((u32)q>127u)q=0;
    const u32 *masks=perfMasks+perfOffsets[2*k];
    const u8 *frame=perfFrames+(k*128+q)*3;
    int off=perfOffsets[2*k+1];
    for(int j=0;j<3;j++){
        const u8 *tile=perfTiles+7*(off+frame[j]);
        for(int col=0;col<7;col++,x++){
            u32 pattern=masks[tile[col]];
            if(k<4)column(bits,x)[1]|=pattern<<12;
            else column(bits,x)[0]|=pattern<<7;
        }
    }
}
int live77_draw(void *c){
    int n=live77.page;
    if(!n)return 0;
    u32 *cv=c,*bits=(u32 *)cv[4];
    if(cv[1]!=128 || cv[2]!=64 || cv[3]!=2 || !bits)return 0;
    for(int i=0;i<256;i++)bits[i]=0;
    int k=live77.last;
    if(n!=1||k<0||k>7)k=-1;
    heading(c,bits,n,k);
    if(n==2){track_page(c);return 1;}
    sidebar(c,bits);
    for(int i=0;i<8;i++){
        int x=33+(i&3)*26,v=live77.v[i],y=i<4?27:0;
        glyph(bits,i,x-10,v);
        if(k==7 && i==7)LABEL(c,x,y,"%s",times89[(u32)v<11?v:4]);
        else if(k==i)LABEL(c,x,y,bipolar(k)&&v>0?"+%d":"%d",v);
        else LABEL(c,x,y,"%s",names[i]);
    }
    return 1;
}
