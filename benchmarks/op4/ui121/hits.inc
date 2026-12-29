/* Transient work in the ColdFire's outgoing frame only. A chord shares
   one attack. Voice tails keep their own offset and choice until re-hit. */
typedef struct {u32 rnd;int mode,count,which,detune,force;} TwinGroup;
typedef struct {int detune,force;} TwinHit;
static TwinGroup twgroup[16];
static TwinHit twhit[16];
static u32 twrandom(TwinGroup *g,unsigned t){
    u32 v=g->rnd;
    if(!v)v=0x63452df1u+0x9e3779b9u*t;
    v^=v<<13;v^=v>>17;v^=v<<5;g->rnd=v;
    return v;
}
static int twpitch(int a,int d){int n=a+d;return n<0?0:n>32512?32512:n;}
static void twin_hits112(u32 voices,u32 on){
    u32 seen=0;
    for(unsigned i=0;voices;i++,voices>>=1){
        if(!(voices&1))continue;
        u16 *s=(u16 *)(FRAME+168+146*i);
        TwinHit *v=twhit+i;
        if(on&(1u<<i)){
            unsigned tr=OWNER77[i];if(tr>=16)tr=i;
            TwinGroup *g=twgroup+tr;
            if(!(seen&(1u<<tr))){
                seen|=1u<<tr;
                int mode=((s[47]>>8)+32)>>6;
                int rate=1+((s[48]>>8)&127)/8;
                int var=(s[44]>>8)&127;
                int prob=(((s[45]>>8)&127)*100+63)/127;
                if(g->mode!=mode){g->count=0;g->which=0;g->mode=mode;}
                if(g->count>=rate)g->count=0;
                if(!g->count){
                    if(mode==1)g->which=g->which==1?2:1;
                    else if(mode==2)g->which=(twrandom(g,tr)%100u<(unsigned)prob)?0:1;
                    else g->which=0;
                }
                if(mode==2&&(prob==0||prob==100))g->which=prob==0;
                g->count++;
                g->force=g->which;
                /* One held pitch deviation for both samples, max +/-25 cents. */
                int r=(int)(twrandom(g,tr)>>16)-32768;
                g->detune=(r*var)/65024;
            }
            v->detune=g->detune;v->force=g->force;
        }
        if(v->force)s[42]=v->force==2?32512:0;
        if(v->detune){
            s[32]=twpitch(s[32],v->detune);
            s[40]=twpitch(s[40],v->detune);
        }
    }
}
