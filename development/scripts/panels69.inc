typedef void (*Draw69)(void *,void *);
static int page69(void *view){
    u32 *vt=*(u32 **)view;
    return ((int(*)(void *))vt[136/4])(view);
}
#define TEXT69(c,x,y,v) ((void (*)(void *,u32,int,int,int,int,const char *,const char *,...))0x40115668u)(c,0x40291760u,x,y,1,0,0,"%s",v)
static void line69(void *c,int x,int y,int w,int h,int inv){
    u32 *a=c,*p=(u32 *)a[4];
    if(!p||a[1]!=128||a[2]<(unsigned)(y+h)||a[3]<2)return;
    for(int k=x;k<x+w;k++)for(int z=y;z<y+h;z++){
        u32 *d=p+k*a[3]+(z>>5),b=0x80000000u>>(z&31);
        if(inv)*d^=b;else *d|=b;
    }
}
static __attribute__((noinline)) const char *number69(char *s,int v){
    char *p=s;
    if(v>=100)*p++='1';
    if(v>=10)*p++='0'+v/10%10;
    *p++='0'+v%10;*p=0;
    return s;
}
static void finish69(void *view,void *c,int pages,int index){
    u32 *vt=*(u32 **)view;
    ((void(*)(void *,void *,int))vt[184/4])(view,c,0);
    ((void(*)(void *,void *,int,int,int))0x4006598a)(view,c,pages,index,7);
}
#include "fx70.inc"
/* One full-level, isolated pulse. DEP and the pattern are shown separately.
   Plot the same limiter slopes as pulse_tick, including early gate closure. */
static void pulse_ramp(void *c,int x,int y,int end,int target){
    int dx=end-x,dy=target>y?target-y:y-target,step=y<target?1:-1,e=dx-dy;
    for(;;){
        line69(c,x,y,1,1,0);
        if(x==end && y==target)break;
        int e2=2*e;
        if(e2> -dy){e-=dy;x++;}
        if(e2<dx){e+=dx;y+=step;}
    }
}
static void pulse_envelope(void *c,const int *v){
    u32 bpm=((volatile u16 *)FRAME)[108];
    if(bpm<1200 || bpm>48000)bpm=14400;
    u32 inc=bpm*pulse_rates[v[4]&7];
    u32 step=(21600000u+inc-1)/inc,gate=((v[1]+1)*168750u+inc-1)/inc;
    u32 up=slew69[v[0]],down=slew69[v[2]];
    u32 attack=(32768+up-1)/up;
    if(attack>gate)attack=gate;
    u32 peak=attack*up;
    if(peak>32768)peak=32768;
    u32 end=gate+(peak+down-1)/down;
    u32 span=end>step?end:step;
    int a=25+(attack*69+span/2)/span;
    int g=25+(gate*69+span/2)/span;
    int r=25+(end*69+span/2)/span;
    int y=41+((peak*9+16384)>>15);
    if(y<43)y=43;
    if(a==25)a++;
    if(g<a)g=a;
    if(r<=g)r=g+1;
    pulse_ramp(c,25,41,a,y);
    line69(c,a,y,g-a+1,1,0);
    pulse_ramp(c,g,y,r,41);
    line69(c,r,41,97-r,1,0);
    if(r-g>3)for(int h=41;h<y-1;h+=2)line69(c,g,h,1,1,0);
    line69(c,g-1,y-1,3,3,0);
    if(g-a>=4){
        if(a-25>3)for(int h=41;h<y-1;h+=2)line69(c,a,h,1,1,0);
        line69(c,a-1,y-1,3,3,0);
    }
}
static void box73(void *c,int x,int y,int w,int h){
    line69(c,x+1,y,w-2,1,0);
    line69(c,x+1,y+h-1,w-2,1,0);
    line69(c,x,y+1,1,h-2,0);
    line69(c,x+w-1,y+1,1,h-2,0);
}
static void tiny74(void *c,int x,int y,const u16 *s){
    while(*s){
        u32 v=*s++;
        for(int i=0;i<15;i++,v>>=1)
            if(v&1)line69(c,x+2-i%3,y+i/3,1,1,0);
        x+=4;
    }
}
static void arrows74(void *c,int x){
    for(int j=0;j<3;j++){
        line69(c,x+j,3-j,1,2*j+1,0);
        line69(c,x+6-j,3-j,1,2*j+1,0);
    }
}
static void meter74(void *c,int i,int value){
    int x=24+i*26;
    box73(c,x,42,19,7);
    line69(c,x+2,44,(value*15+63)/127,3,0);
}
/* Shared 67 x 22 plot. The selection mark belongs below this frame. */
static void pattern74(void *c,u32 sound,const int *v){
    box73(c,35,10,67,22);
    for(u32 k=0;k<16;k++){
        int x=37+4*k,n=pulse_step(sound,k);
        if(k<(u32)v[5]){
            if(n&8)line69(c,x,16,3,2+(n&7)*12/7,0);
            else for(int y=16;y<=28;y+=3)line69(c,x+1,y,1,1,0);
            line69(c,x,12,3,(n&8)?2:1,0);
        }else line69(c,x+1,12,1,1,0);
    }
}
static void overview74(void *c,const int *v,int showE,int showH,int lockE,int lockH){
    static const char *const rate[]={"1/2","1/4","1/4T","1/8","1/8T","1/16","16T","1/32"};
    /* A small vertical switch and a speed readout leave four pixels per step. */
    box73(c,25,12,7,18);
    line69(c,27,v[7]?23:14,3,4,0);
    TEXT69(c,30,1,showE?(v[7]?"ON":"OFF"):"RSET");
    if(lockE)line69(c,20,0,21,7,1);
    tiny74(c,54,1,tiny_yes);
    line69(c,52,0,15,7,1);
    tiny74(c,70,1,tiny_edit);
    box73(c,103,12,21,18);
    TEXT69(c,113,18,rate[v[4]&7]);
    TEXT69(c,113,1,"SPD");
    if(showH)line69(c,104,13,19,16,1);
    if(lockH)line69(c,103,0,21,7,1);
}
static void side74(void *c,int x,const char *label,int value,int active,int lock){
    char num[4];
    TEXT69(c,x,22,number69(num,value));
    TEXT69(c,x,13,label);
    if(active)line69(c,x-7,21,15,7,1);
    if(lock)line69(c,x-8,12,17,7,1);
}
static void edit74(void *c,u32 sound,const int *v,int showE,int showH,int lockE,int lockH){
    u32 cursor=pulse_index(sound);
    box73(c,18,10,18,22);
    box73(c,101,10,22,22);
    side74(c,27,"LEV",v[6],showE,lockE);
    side74(c,112,"LEN",v[5],showH,lockH);
    line69(c,37+cursor*4,8,3,2,0);
    char step[4];
    arrows74(c,21);
    TEXT69(c,35,1,number69(step,cursor+1));
    tiny74(c,46,1,tiny_fn);
    line69(c,45,0,9,7,1);
    arrows74(c,56);
    tiny74(c,65,1,tiny_rot);
    tiny74(c,96,1,tiny_no);
    line69(c,94,0,11,7,1);
    tiny74(c,108,1,tiny_exit);
}
void fx69_draw(void *view,void *c){
    if(page69(view)!=38){pulse_editor_view=0;((Draw69)0x40065a0c)(view,c);return;}
    static const char *const labels[]={"ATK","GATE","REL","DEP"};
    /* The preview needs LEN and the envelope needs SPD even when hidden.
       Always resolve by the persistent IDs, never by the other mode's knobs. */
    static const u16 id[8]={335,337,336,340,333,334,338,339};
    int v[8];
    u8 locks[8];
    for(int i=0;i<8;i++){
        locks[i]=0;
        int raw=((Get)0x4006538e)(view,id[i],&locks[i]);
        /* Missing Q8.8 value from an unbound view is not full depth. */
        v[i]=(i==3 && (u16)raw==0xffff)?0:(raw>>8)&127;
    }
    u32 sound=lfo4_get_sound;
    int editing=editor73(view,sound);
    void *focus=(u8 *)view+148;
    if(editing)pulse_envelope(c,v);
    for(int i=0;i<4;i++){
        char num[4];
        int x=33+26*i;
        const char *s=labels[i];
        if(((Select)0x40113558)(focus,i)&255)s=number69(num,v[i]);
        TEXT69(c,x,34,s);
        if(locks[i])line69(c,x-11,33,23,7,1);
        if(!editing||i==3)meter74(c,i,v[i]);
    }
    int showE=((Select)0x40113558)(focus,4)&255;
    int showH=((Select)0x40113558)(focus,7)&255;
    pattern74(c,sound,v);
    if(editing)edit74(c,sound,v,showE,showH,locks[6],locks[5]);
    else overview74(c,v,showE,showH,locks[7],locks[4]);
    finish69(view,c,2,1);
}
#include "eq70.inc"
