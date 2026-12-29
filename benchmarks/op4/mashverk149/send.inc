/* One control byte per voice per block. A transaction always starts at MIX.
   A changed owner immediately invalidates the capture on that voice. */
typedef struct {u32 owner,kind;u16 p,gen;u8 a[8];} Tx100;
static Tx100 tx100[16];
static unsigned blocks100(unsigned size,unsigned sync){
    if(!sync)return 8+(size*size*1000u)/16129;
    static const u8 units[]={3,6,8,12,16,24,32,48,64,72,96,144};
    unsigned bpm=((volatile u16 *)FRAME)[108];
    if(bpm<1200||bpm>48000)bpm=14400;
    unsigned n=(112500u*units[(size*12)>>7]+bpm/2)/bpm;
    return n<8?8:n>1023?1023:n;
}
static void txfx100(unsigned i,const u16 *v,unsigned a){
    Tx100 *x=tx100+i;
    unsigned kind=machine100(v[13]);
    if(x->owner!=a||x->kind!=kind){
        x->owner=a;x->kind=kind;x->p=0;x->gen^=256;
    }
    unsigned p=x->p;
    if(!p){
        for(unsigned j=0;j<8;j++)x->a[j]=knob100(v,j);
        if(kind==7){
            /* 14-bit delay, four samples per unit, at most 65532 samples. */
            unsigned t=x->a[0],units=12+(t*t*14400u)/16129;
            if(x->a[4]){
                static const u8 grid[]={3,6,8,12,16,24,32,48,64,72,96,144};
                unsigned bpm=((volatile u16 *)FRAME)[108];
                if(bpm<1200||bpm>48000)bpm=14400;
                units=(900000u*grid[(t*12)>>7]+bpm/2)/bpm;
            }
            if(units>16383)units=16383;
            x->a[0]=units&127;x->a[4]=units>>7;
        }
        if(kind==3){
            unsigned n=blocks100(x->a[0],x->a[4]);
            x->a[0]=n&255;x->a[4]=n>>8;
        }
    }
    *(u16 *)(FRAME+298+146*i)= (kind==8?0x5080:kind==7?0x6080:tag100(kind))|(p<<9)|x->gen|x->a[(p+7)&7];
    x->p=(p+1)&7;
}
