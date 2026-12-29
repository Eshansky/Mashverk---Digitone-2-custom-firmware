// Offline TRX-CP audition model, driven by the project's host/init/trig words.
// Compile without FMA. See dnfw/md/trx2.py for the reference Q23 and float kernels.
#include <stdint.h>
#include <string.h>
#include <math.h>
static inline int sat(int x){return x>8388607?8388607:x< -8388608?-8388608:x;}
static inline int mul(int x,int y,int fast){
    if(fast) return sat((int)nearbyintf(((float)x*y-4194304.f)*0x1p-23f));
    return sat((int)(((int64_t)x*y)>>23));
}
static int coef(int *a){
    float hi,lo;
    memcpy(&hi,a,4); memcpy(&lo,a+1,4);
    return (int)(4096*hi+lo);
}
static int filter(int *a,int x,int hp,int fast){
    int *s=a+(hp?4:6);
    int c=coef(a),g=coef(a+2),k=hp?0:coef(a+4);
    int y=fast?(int)(((float)c*s[0]+(float)g*s[1]+(float)k*x)*0x1p-22f)
              :(int)(((int64_t)c*s[0]+(int64_t)g*s[1]+(int64_t)k*x)>>22);
    if(hp){ y+=s[2]-2*s[3]+x; s[2]=s[3];s[3]=x; }
    s[0]=s[1];s[1]=sat(y);return s[1];
}
static int pair(int *a,int x,int hp,int fast){
    return filter(a+8,filter(a,x,hp,fast),hp,fast);
}
static int noise(int *s){
    int x=(s[6]+s[7])&0xffffff;
    s[6]=s[7];s[7]=x;
    return x>=0x800000?x-0x1000000:x;
}
void render(int *w,float *out,int blocks,int mask){
    int *s=w+64;
    for(int b=0;b<blocks;b++){
        int room[32],level=w[11];
        w[11]=mul(level,w[4],0);
        for(int i=0;i<32;i++)
            room[i]=mul(level,pair(s+42,noise(s),0,mask&1),mask&8);
        int k=0;
        while(k<3 && !w[12+k])k++;
        if(k<3)w[12+k]--;
        int *lev=k<2?w+1+k:s+k-1;
        s[0]=sat(s[0]+*lev);*lev=0;
        int decay=k?s[2+k]:w[3];
        for(int i=0;i<32;i++){
            int u=mul(s[0],noise(s),mask&16);
            s[0]=mul(s[0],decay,0);
            u=pair(s+8,u,1,mask&4);
            int x=s[24];s[24]=s[25];s[25]=u;
            x=pair(s+26,x,0,mask&2);
            *out++=((x+room[i])>>2)*0x1p-23f;
        }
    }
}
