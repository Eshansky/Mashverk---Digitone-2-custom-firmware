/* Selectors, reset switches and destinations cannot themselves be targeted. */
static inline int env105(unsigned k){
    return k==101||k==102||k==103||k==105||k==108;
}
static inline int allowed105(unsigned m,unsigned k){
    if(m==5)return 0;
    if(m==0)return k==109||k==110||(k>=111&&k<=113)||k==116;
    if(m==1)return k==117||k==119;
    if(m==7&&k==124)return 0;
    return k>=120&&k<=127&&(m!=3||(k!=124&&k!=125));
}
static inline unsigned record105(unsigned m,unsigned k){
    if(env105(k))return k==108?329:220+k;
    if(!allowed105(m,k))return 0;
    return k<117?k+224:k+233+(m==7?32:m==6?24:m==4?16:m==3?8:0);
}
unsigned id105(u32 a,unsigned k){
    return a && k>=101 && k<=127 ? record105(machine100(ext_get(a,13)),k):0;
}
void append105(u32 *set,u32 **vec,u32 mask){
    if(!set||!vec||!vec[0]||mask==0 || (mask!=0x1e00 && mask!=0xe00 && mask!=0x600 && mask!=0x200))return;
    if(!*set||((u32 *)*set)[20]!=0x40036720u)return;
    u32 *holder=(u32 *)set[4];
    if(!holder||!*holder)return;
    u32 a=((u32(*)(u32 *))((u32 *)*holder)[10])(holder);
    if(!a || ((u8 *)a)[222]==4)return;
    u32 m=machine100(ext_get(a,13));
    for(unsigned k=mask==0x200?109:101;k<=127;k++){
        u32 id=record105(m,k);
        if(id && vec[1]<vec[2])*vec[1]++=id;
    }
}

/* Slot numbers above 100 have per-voice signed contributions, never an
   index into the next voice. Reset the valid bitmap every evaluator call. */
typedef struct {int slot[3],amount[3];} Routed105;
static Routed105 routed105[16];
static unsigned live105;
void collect105(unsigned i,unsigned j,unsigned k,int amount){
    if(i>=16 || j>=3 || k<101 || k>127)return;
    Routed105 *r=routed105+i;
    if(!(live105&(1u<<i))){
        live105|=1u<<i;
        r->slot[0]=r->slot[1]=r->slot[2]=0;
    }
    r->slot[j]=k;r->amount[j]=amount;
}
/* ENV -> LFO -> ... -> ENV is disabled at the ENV output. */
static int cycle105(const u16 *p,unsigned dst){
    for(unsigned i=0;i<3 && dst && dst<=24;i++)dst=p[4+8*((dst-1)>>3)]>>8;
    return env105(dst);
}
static inline int bound105(int x,int lo,int hi){
    return x<lo?lo:x>hi?hi:x;
}
static void target105(u16 *v,unsigned k,int d){
    if(!d)return;
    if(env105(k)){
        int j=k-101;
        v[j]=bound105(v[j]+d,0,k==108?32767:32512);
        return;
    }
    unsigned m=machine100(v[13]);
    if(!allowed105(m,k))return;
    if(!m){
        int lo=k==110?1:0,hi=k==109?7:k==110?16:127;
        if(k==109||k==110)d=(d*(hi-lo))/127;
        int j=k-101;
        v[j]=bound105(v[j]+d,lo<<8,hi<<8);
        return;
    }
    int step=d<0?-((-d+128)>>8):(d+128)>>8;
    if(m==1){
        unsigned sh=k==119?8:0;
        int n=bound105(((v[13]>>sh)&127)+step,0,k==117?126:127);
        v[13]=(v[13]&~(127u<<sh))|((unsigned)n<<sh);
        return;
    }
    unsigned j=lane100(k-120);
    v[j]=(v[j]&0xff00)|bound105((v[j]&127)+step,0,127);
}
static void copy105(u16 *out,const u16 *in){
    for(unsigned j=0;j<20;j++)out[j]=in[j];
}
