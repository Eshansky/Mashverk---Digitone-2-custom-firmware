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
    if(v<0){*p++='-';v=-v;} if(v>=100)*p++='1';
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
static const u16 shift_hz[]={0,1,2,3,4,5,6,7,8,9,10,12,14,16,18,20,22,24,26,28,30,35,40,45,50,55,60,65,70,75,80,85,90,95,100,110,120,130,140,150,160,170,180,190,200,225,250,275,300,325,350,375,400,450,500,550,600,650,700,800,900,1000,1250,1500};
/* Frozen artwork, packed by column in the display buffer order. */
static const u32 idle113[]={
    0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,
    0x0000001cu,0x00000000u,0x00000022u,0x00000000u,0x00000022u,0x00000000u,0x00000022u,0x00000000u,
    0x0000001cu,0x00000000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,
    0x00000008u,0x00000000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,
    0x00000008u,0x00000000u,0x00000008u,0x00000000u,0x1ff00008u,0x00040000u,0x1ff00008u,0x01000000u,
    0x1f30003cu,0x01000000u,0x1af00042u,0x07c00000u,0x1af00081u,0x01000000u,0x1c300081u,0x01000000u,
    0x1ff00081u,0x00000000u,0x183000f1u,0x00000000u,0x1ab00081u,0x00000000u,0x1ab20081u,0x00000000u,
    0x1bb1bff1u,0x00000000u,0x1ff0d001u,0x0001f000u,0x1b705001u,0x00062000u,0x1ab03002u,0x00184000u,
    0x1ab01ffdu,0xfc284000u,0x1db00008u,0x03268000u,0x1ff00008u,0x00c18000u,0x1ff00008u,0x00208000u,
    0x1ff00008u,0x40110000u,0x00007c08u,0x40090000u,0x00005408u,0x41c90000u,0x00005408u,0x00e60000u,
    0x00002808u,0x22f40000u,0x00000008u,0x20f20000u,0x04800c08u,0x20f20000u,0x05405008u,0x20f20000u,
    0x05405008u,0x3ff10000u,0x02403c08u,0x5fe16000u,0x00000008u,0x8fc1a000u,0x07c07c09u,0x80014000u,
    0x0540240au,0x80014000u,0x05402409u,0x80018000u,0x04401808u,0x80018000u,0x00000008u,0x80014000u,
    0x07c07808u,0x80012000u,0x0400140bu,0x80013000u,0x04001409u,0x8001c000u,0x00007808u,0x81c10000u,
    0x07c00008u,0x40e10000u,0x05404808u,0x22f10000u,0x05405408u,0x20f10000u,0x04405408u,0x20f20000u,
    0x00002408u,0x20f20000u,0x03800008u,0x3ff20000u,0x0440483cu,0x5fe20000u,0x04405442u,0x4fc40000u,
    0x02805481u,0x400a0000u,0x000024f1u,0x00090000u,0x00400081u,0x00110000u,0x07c00081u,0x00210000u,
    0x00400081u,0x00c18000u,0x000000f1u,0x03268000u,0x00000081u,0xfc288000u,0x00000081u,0x00104000u,
    0x00000081u,0x000c2000u,0x07c00042u,0x0003f000u,0x0140003cu,0x00000000u,0x01400008u,0x00000000u,
    0x00400008u,0x00000000u,0x00000008u,0x00000000u,0x04400008u,0x00000000u,0x02800008u,0x00000000u,
    0x01000008u,0x00080000u,0x02800008u,0x00080000u,0x04400008u,0x003e0000u,0x00000008u,0x00080000u,
    0x00000008u,0x00080000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,
    0x00000008u,0x01000000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,0x00000008u,0x00000000u,
    0x00000008u,0x00000000u,0x00000008u,0x00000000u,0x0000001cu,0x00000000u,0x00000022u,0x00000000u,
    0x00000022u,0x00000000u,0x00000022u,0x00000000u,0x0000001cu,0x00000000u,0x00000000u,0x00000000u
};
static const u32 bypass113[]={
    0x00000004u,0x00000000u,0x00000004u,0x00000000u,0x00000004u,0x00000000u,0x00000004u,0x00000000u,
    0x00000004u,0x00000000u,0x00000004u,0x01e00000u,0x0000000fu,0xf6400000u,0x000000f9u,0x08800000u,
    0x00000109u,0x04800000u,0x000000f1u,0x03000000u,0x00000011u,0x1b000000u,0x0000000eu,0x9f000000u,
    0x00000004u,0x9d000000u,0x00000004u,0xfd000000u,0x00000004u,0x79000000u,0x00000005u,0x01000000u,
    0x00000007u,0x01000000u,0x00000005u,0x01000000u,0x00000005u,0x01000000u,0x00000004u,0x19000000u,
    0x00000004u,0x9d000000u,0x00000004u,0x9d000000u,0x0000000eu,0xfd000000u,0x00000011u,0x7b000000u,
    0x00000019u,0x03000000u,0x00000011u,0x03000000u,0x00000011u,0x04800000u,0x0000000eu,0x08800000u,
    0x00000005u,0xf6400000u,0x00000004u,0x01e00000u,0x00000004u,0x00000000u,0x00000004u,0x00000000u,
    0x00000004u,0x00000000u,0x00000004u,0x00000000u
};
static const u32 reverse113[]={
    0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000007u,0x00000000u,0x00000000u,0x00800000u,
    0x0000000fu,0x81c00000u,0x00000000u,0x03e00000u,0x00000007u,0x06b00000u,0x00000000u,0x0c980000u,
    0x0000001fu,0xc8880000u,0x00000000u,0x00800000u,0x0000000fu,0x80800000u,0x00000000u,0x00800000u,
    0x0000003fu,0xe0800000u,0x00000000u,0x00800000u,0x0000000fu,0x80800000u,0x00000000u,0x00800000u,
    0x0000003fu,0xe0800000u,0x00000000u,0x00800000u,0x000000ffu,0xf8800000u,0x00000000u,0x00800000u,
    0x0000001fu,0xc0800000u,0x00000000u,0x00800000u,0x0000007fu,0xf0800000u,0x00000000u,0x00800000u,
    0x000001ffu,0xfc800000u,0x00000000u,0x00800000u,0x000000ffu,0xf8800000u,0x00000000u,0x00800000u,
    0x0000000fu,0x80800000u,0x00000000u,0x01000000u,0x00000007u,0x02000000u,0x00000000u,0x1c000000u,
    0x00000000u,0x00000000u,0x00000000u,0x00000000u
};
static void stamp113(void *c,const u32 *art,int x,int w){
    const u32 *a=c;
    if(!a[4]||a[1]!=128||a[2]!=64||a[3]!=2)return;
    u32 *p=(u32 *)a[4]+2*x;
    for(int k=0;k<2*w;k++)p[k]|=art[k];
}
/* One focus and bandwidth marker per all-pass cascade. The horizontal
   coordinate follows the frequency encoder's logarithmic scale. */
static void phase119(void *c,int y,int freq,int width){
    int cursor=4+(freq*36+63)/127;
    int span=2+(width*14+63)/127;
    int last=0;
    for(int i=0;i<=44;i++){
        int d=i-cursor;
        int h=(12*span*span)/(span*span+d*d);
        if(i)pulse_ramp(c,23+i,y+9+last,24+i,y+9+h);
        if(i%4==2)line69(c,24+i,y+7,1,1,0);
        last=h;
    }
    for(int i=0;i<3;i++)line69(c,23+cursor+i,y+21,1,1,0);
    line69(c,24+cursor,y+22,1,2,0);
    for(int j=0;j<2;j++){
        int k=cursor+(j?span:-span);
        if(k>0&&k<44)line69(c,24+k,y+12,1,3,0);
    }
}
static void stages119(void *c,int x,int y,int n){
    for(int i=0;i<4;i++){
        int a=n*4-127*i,h=6+3*i;
        int z=x-1+6*i;
        box73(c,z,y+8,5,h);
        if(a>0)line69(c,z+2,y+10,1,a>=127?h-4:1+(h-5)*a/127,0);
    }
}
static void blend119(void *c,int x,int y,int n){
    int p=x+(18*n+63)/127;
    pulse_ramp(c,x,y+20,x+18,y+10);
    pulse_ramp(c,x,y+10,x+18,y+20);
    for(int i=0;i<3;i++){
        line69(c,p-i,y+9-i,2*i+1,1,0);
        line69(c,p-i,y+21+i,2*i+1,1,0);
    }
}
/* The stock MachineSelectionView uses the six-pixel face and a 7px
   inverse line. Use the same coordinates without creating C++ menu items. */
typedef void (*InsFont98)(void *,u32,int,int,int,const char *,...);
#define INS98 ((InsFont98)0x4011545cu)
static void menu98(void *c){
    u32 *a=c;
    if(!a[4]||a[1]!=128||a[2]!=64||a[3]!=2)return;
    u32 *p=(u32 *)a[4];
    for(int j=0;j<256;j++)p[j]=0;
    u32 tr=*(volatile u8 *)0x42431a6c;
    INS98(c,0x44507ef8,18,58,0,(const char *)0x40215c2e,1+(tr&15));
    line69(c,0,57,128,7,1);
    static const char *const names[]={"BYPASS","PULSE GATE","FREQ SHIFT","TAPE","REVERSE","DISPERSER","WAVEFOLD","DUB ECHO","COMPRESSOR"};
    int first=menu_type>5?menu_type-5:0;
    for(int i=first;i<first+6;i++){
        int y=48-7*(i-first);
        INS98(c,0x44507ee0,50,y,0,names[i]);
        if((u32)i==(shift_visible==5?0:shift_visible>=6?shift_visible:shift_visible+1)){
            line69(c,113,y,3,5,0);
            line69(c,112,y+1,1,3,0);line69(c,116,y+1,1,3,0);
        }
        else line69(c,114,y+2,1,1,0);
        if((u32)i==menu_type)line69(c,48,y-1,71,7,1);
    }
    /* Small static machine symbol in the left column. */
    if(first)for(int i=0;i<3;i++)line69(c,120-i,53-i,1+2*i,1,0);
    if(first<3)for(int i=0;i<3;i++)line69(c,120-i,12+i,1+2*i,1,0);
    if(menu_type==8){
        line69(c,6,21,1,26,0);line69(c,6,21,32,1,0);
        for(int j=2;j<29;j+=3)line69(c,6+j,21+j,1,1,0);
        pulse_ramp(c,6,21,20,35);pulse_ramp(c,20,35,37,39);
        for(int j=23;j<34;j+=3)line69(c,20,j,1,1,0);
    }else if(menu_type==6){
        for(int i=0;i<4;i++){
            pulse_ramp(c,5+8*i,33,9+8*i,44);
            pulse_ramp(c,9+8*i,44,13+8*i,25);
        }
    }else if(menu_type==7){
        for(int i=0;i<4;i++){
            int x=6+8*i,b=22+3*i;
            box73(c,x,b,5,25-6*i);
        }
    }else if(menu_type==0){
        stamp113(c,bypass113,5,34);
    }else if(menu_type==5){
        static const signed char sw[]={0,0,0,0,0,1,7,-9,8,-7,4,1,-5,-2,3,3,1,-2,-3,-2,0,1,2,2,1,0,-1,-1,-1,0,0,0};
        for(int j=1;j<32;j++)pulse_ramp(c,4+j,34+sw[j-1],5+j,34+sw[j]);
    }else if(menu_type==3){
        box73(c,6,24,31,20);box73(c,10,29,23,11);
        for(int i=0;i<2;i++){
            int x=12+13*i;
            box73(c,x,31,6,7);line69(c,x+2,33,2,3,0);
        }
        line69(c,13,26,17,1,0);
    }else if(menu_type==4){
        stamp113(c,reverse113,5,34);
    }else if(menu_type==2){

        for(int i=0;i<3;i++){
            int x=9+9*i;
            line69(c,x,26,1,15-4*i,0);
            line69(c,x+4,26,3,15-4*i,0);
        }
        line69(c,7,25,29,1,0);
        line69(c,15,45,13,1,0);
        for(int i=1;i<4;i++)line69(c,27-i,45-i,1,2*i+1,0);
    }else{
        int h=30;
        for(int i=0;i<7;i++){
            int x=7+i*4;
            line69(c,x,h,5,1,0);
            if(i<6){line69(c,x+4,30,1,13,0);h=72-h;}
        }
    }
    INS98(c,0x44507ef8,21,14,2,"FX");
    line69(c,19,5,5,2,0);
    TEXT69(c,59,1,"YES");line69(c,50,0,19,7,1);
    TEXT69(c,78,1,"SET");
    TEXT69(c,96,1,"NO");line69(c,89,0,14,7,1);
    TEXT69(c,115,1,"EXIT");
}
/* Stock cell graphics from op4_graph.inc in the FX translation unit. */
static void bitmap99(void *c,u32 art,int x,int y){
    ((void(*)(void *,u32,int,int,int))0x401157fc)(c,art,x,y,0);
}
static void dial99(void *c,int x,int y,int v,int bipolar){
    if(v<0)v=0;
    if(v>127)v=127;
    if(bipolar){
        ((void(*)(int,int,void *,int,int))0x400bd206)(0,v<<8,c,x,y);
    }else{
        u32 img=((u32(*)(u32,int,int))0x40115ca8)(0x4464580c,12+(v*72+63)/127,0);
        bitmap99(c,img,x,y);
    }
}
static void switch99(void *c,int x,int y,int v){
    ((void(*)(int,int,void *,int,int))0x400bc414)(0,!!v<<8,c,x,y);
}
/* 23px frame. In the native face, five glyphs can touch both edges.
   Keep one blank pixel on both sides, even at -2.00 and 1/128. */
static void framed100(void *c,int x,int y,const char *s){
    static const u16 pixels[]={0x7b6f,0x2c97,0x73e7,0x73cf,0x5bc9,0x79cf,0x79ef,0x7252,0x7bef,0x7bcf,0x1c0,0x2,0x12a4,0x7492};
    box73(c,x-2,y+7,23,17);
    if(!s[0]||!s[1]||!s[2]||!s[3]||!s[4]){TEXT69(c,x+9,y+13,s);return;}
    for(int k=0;k<5;k++){
        int v=s[k],n=v=='-'?10:v=='.'?11:v=='/'?12:v=='T'?13:v-'0';
        if((unsigned)n>=14)continue;
        unsigned bits=pixels[n];
        for(int r=0;r<5;r++,bits>>=3){
            int a=bits&7;
            if(a==5){line69(c,x+4*k,y+13+r,1,1,0);line69(c,x+4*k+2,y+13+r,1,1,0);}
            else if(a)line69(c,x+4*k+((a&4)?0:(a&2)?1:2),y+13+r,a==7?3:(a==6||a==3)?2:1,1,0);
        }
    }
}
static void mix121(void *c,int x,int y,int n){
    box73(c,x+5,y+7,9,17);
    if(n)line69(c,x+7,y+9,5,1+n*12/127,0);
    for(int i=0;i<5;i++)line69(c,x+1,y+9+i*3,2,1,0);
}
/* Two rows of parameter metadata, displayed on the native FX grid. */
static void page100(void *view,void *c,u32 a,int m){
    const u16 *v=ext_find(a);
    if(!v || m<2 || m>8 || m==5)return;
    u16 tmp146[20];
    unsigned mask146=0;
    if(held98(view)){
        copy105(tmp146,v);v=tmp146;mask146=preview146(view,m,tmp146);
    }
    if(m==8){
        unsigned t=*(volatile u8 *)0x42431a6cu;
        if(t<16){
            volatile u32 *x=(volatile u32 *)0x4689f000u;
            volatile u32 *d=x+16;
            u32 now=*(volatile u32*)0x4058e8d4u;
            unsigned h=(x[24+(t>>2)]>>((t&3)*4))&15;
            if(d[1]!=t+17||d[4]!=x[0])d[5]=now;
            if(x[28]==t && x[30]<=15 && x[30]>h)h=x[30];
            if(now-d[5]>=112u)h=0;
            if(d[1]==t+17 && d[2]<=15 && d[2]>h && now-d[3]<225u){
                unsigned fall=1+(now-d[3])/24u;
                if(h+fall<d[2])h=d[2]-fall;
            }
            d[1]=t+17;d[2]=h;d[3]=now;d[4]=x[0];d[0]=1;
            /* Negative scale, top down. Keep the native TRK/LEV strip intact. */
            line69(c,17,50,5,1,0);
            for(int k=0;k<5;k++)line69(c,17,48-k*9,1,1,0);
            for(unsigned k=0;k<h;k++)line69(c,19,47-3*k,3,2,0);
        }
    }
    static const u8 order139[]={0,2,3,6,1,5,4,7};
    for(unsigned pos=0;pos<8;pos++){
        unsigned j=m==8?order139[pos]:pos;
        int x=24+26*(pos%4),y=pos<4?27:0,n=knob100(v,j);
        int turn=((Select)0x40113558)((u8 *)view+148,pos)&255;
        const char *name=labels100[8*(m>=6?m-3:m-2)+j];
        char b[12];
        if(m==8){
            /* Native compressor glyphs. RAT and RNG retain insert units. */
            static const u32 paint[]={0x400bc0a2,0,0x400bc056,0x400bc056,
                0x400bc13a,0,0x400c0822,0x400bc0ee};
            if(j==1){
                int q=10+(n*60+63)/127;
                /* OS 1.11 Ratio art with the value cut into the lower edge.
                   Intermediate tenths follow the same knee and a 3x5 face. */
                int idx=q==15?0:q==20?1:q==30?2:q==40?3:q==60?4:-1;
                if(idx>=0)((void(*)(int,int,void *,int,int))0x400bc186)(0,idx<<8,c,x,y+7);
                else{
                    static const u16 num[]={0x7b6f,0x2c97,0x73e7,0x73cf,0x5bc9,0x79cf,0x79ef,0x7249,0x7bef,0x7bcf};
                    int base=y+7;
                    line69(c,x+2,base+16,15,1,0);
                    line69(c,x+1,base+1,1,15,0);
                    line69(c,x+17,base+6,1,10,0);
                    line69(c,x+2,base,q%10?6:12,1,0);
                    for(int k=3;k<17;k+=2)line69(c,x+k,base+8,1,1,0);
                    pulse_ramp(c,x+3,base+2,x+6,base+8);
                    int w=3*q/10;if(w>9)w=9;
                    pulse_ramp(c,x+6,base+8,x+6+w,base+8+(w*20+q/2)/q);
                    for(int k=0;k<2;k++){
                        if(k==1&&!(q%10))break;
                        int digit=k?q%10:q/10,xx=k||q%10==0?15:9;
                        for(int z=0;z<15;z++)if(num[digit]&(1u<<(14-z)))
                            line69(c,x+xx+z%3,base+4-z/3,1,1,0);
                    }
                    if(q%10)line69(c,x+13,base,1,1,0);
                }
            }else if(j==5){
                /* Bracket spans zero down to the allowed reduction. */
                int h=(14*n+63)/127;
                line69(c,x+1,y+22,17,1,0);
                for(int r=0;r<5;r++)line69(c,x+1,y+8+3*r,2,1,0);
                line69(c,x+9,y+22-h,1,1+h,0);
                line69(c,x+5,y+22-h,9,1,0);
                if(h>=4){
                    pulse_ramp(c,x+7,y+25-h,x+9,y+23-h);
                    pulse_ramp(c,x+9,y+23-h,x+11,y+25-h);
                }
                if(turn)name=number69(b,(36*n+63)/127);
            }else if(j==6){
                /* Gain has a dedicated baseline like the AMP level meter. */
                mix121(c,x,y,n);
                line69(c,x+15,y+20,5,1,0);line69(c,x+17,y+18,1,5,0);
                if(turn)name=number69(b,(18*n+63)/127);
            }else{
                ((void(*)(int,int,void *,int,int))paint[j])(0,n<<8,c,x,y+7);
                if(turn)name=number69(b,j==0?-48+(48*n+63)/127:j==6?(18*n+63)/127:n);
            }
        }else if(m==6){
            if(j==0){
                int bias=knob100(v,1)-64, round=knob100(v,2),prev=0;
                /* One phase plot for A..C. Fold a bipolar input and round its peaks. */
                box73(c,21,34,77,17);
                for(int k=24;k<96;k+=4)line69(c,k,42,1,1,0);
                for(int k=36;k<50;k+=3)line69(c,59,k,1,1,0);
                for(int k=-35;k<=35;k++){
                    int p=(((k*(128+6*n))/35+bias*2+128)&511);
                    int t=p<256?p-128:384-p;
                    int h=t*(16384+round*(128-(t<0?-t:t)))/16384;
                    h=42+(h*6+(h<0?-64:64))/128;
                    if(k>-35)pulse_ramp(c,58+k,prev,59+k,h);
                    prev=h;
                }
            }else if(j==3||j==4){
                int q=x+2+(n*14+63)/127;
                if(j==3){
                    line69(c,x,y+20,q-x+1,1,0);
                    pulse_ramp(c,q,y+20,q+2,y+10);
                    line69(c,q+2,y+10,x+17-q,1,0);
                }else{
                    line69(c,x,y+10,q-x-1,1,0);
                    pulse_ramp(c,q-2,y+10,q,y+20);
                    line69(c,q,y+20,x+19-q,1,0);
                }
                for(int h=8;h<24;h+=3)line69(c,q,y+h,1,1,0);
            }else if(j==5)dial99(c,x,y+7,n,1);
            else if(j==6)((void(*)(int,int,void*,int,int,int))0x400bc836u)(0,n<<8,c,x,y+8,0);
            else if(j==7)mix121(c,x,y,n);
            if(turn)name=number69(b,(j==1||j==5)?n-64:n);
        }else if(m==7 && j==0 && !knob100(v,4)){
            int ms=1+n*n*1200/16129;
            char *p=b+10;*p=0;
            do{*--p='0'+ms%10;ms/=10;}while(ms);
            framed100(c,x,y,p);
            if(turn)name="MS";
        }else if(m==7 && j==1){
            for(int i=0,h=15;i<5;i++){
                line69(c,x+1+4*i,y+7,2,h,0);h=1+h*n/144;
            }
            if(turn)name=number69(b,n);
        }else if(m==4 && (j&3)<3){
            static const u16 hz[2][128]={{45,47,49,52,54,56,59,62,65,68,71,74,77,81,85,89,93,97,102,106,111,116,122,127,133,139,146,152,160,167,175,183,191,200,209,219,229,240,251,262,274,287,300,314,329,344,360,377,394,412,431,451,472,494,517,541,566,592,619,648,678,709,742,776,812,849,889,930,973,1018,1065,1114,1166,1219,1276,1335,1396,1461,1529,1599,1673,1751,1832,1916,2005,2097,2194,2296,2402,2513,2629,2751,2878,3011,3150,3296,3448,3608,3775,3949,4132,4323,4523,4732,4951,5179,5419,5669,5932,6206,6493,6793,7107,7436,7779,8139,8515,8909,9321,9752,10203,10675,11168,11685,12225,12790,13381,14000},{35,36,38,40,41,43,45,46,48,50,52,55,57,59,62,64,67,70,73,76,79,82,85,89,93,96,100,104,109,113,118,123,128,133,139,144,150,157,163,170,177,184,192,200,208,217,226,235,245,255,265,276,288,300,312,325,338,352,367,382,398,414,431,449,468,487,507,528,550,573,596,621,647,673,701,730,760,792,824,859,894,931,969,1010,1051,1095,1140,1187,1236,1287,1341,1396,1454,1514,1576,1641,1709,1780,1854,1930,2010,2093,2180,2270,2363,2461,2563,2669,2779,2894,3014,3138,3268,3403,3544,3690,3843,4002,4167,4339,4519,4705,4900,5103,5313,5533,5762,6000}};
            if((j&3)==2){
                stages119(c,x,y,n);
                if(turn)name=number69(b,n);
            }else{
                if(!(j&1))phase119(c,y,n,knob100(v,j+1));
                if(turn){
                    int h=hz[j&1][n];
                    char *d=b+10;*d=0;
                    do{*--d='0'+h%10;h/=10;}while(h);
                    name=d;
                }
            }
        }else if(m==4 && j==3){
            blend119(c,x,y,n);
            if(turn)name=number69(b,n);
        }else if(limit100(m,j)==1){
            switch99(c,x,y+7,n);
            if(turn)name=n?"ON":"OFF";
        }else if((m==3||m==7) && j==0 && knob100(v,4)){
            framed100(c,x,y,division100[(n*12)>>7]);
        }else if(m==3 && j==2){
            int q=(100*n+32)/64;
            if(n==127)q=200;
            char *p=b;
            *p++='0'+q/100;*p++='.';*p++='0'+q/10%10;*p++='0'+q%10;*p=0;
            framed100(c,x,y,b);
        }else if(m==2 && j<2){
            static const signed char wave[16]={0,3,6,7,8,7,6,3,0,-3,-6,-7,-8,-7,-6,-3};
            int last=y+15;
            for(int k=0;k<=16;k++){
                int sample=wave[(k*(j?3:1))&15];
                int next=y+15+(sample*(16+n)+(sample<0?-71:71))/143;
                int lo=next<last?next:last,hi=next>last?next:last;
                line69(c,x+1+k,lo,1,hi-lo+1,0);last=next;
            }
            if(turn)name=number69(b,n);
        }else if(m==3 && j==3){
            int w=1+(n*7+63)/127;
            pulse_ramp(c,x+1,y+7,x+1+w,y+23);
            pulse_ramp(c,x+1+w,y+23,x+17-w,y+23);
            pulse_ramp(c,x+17-w,y+23,x+17,y+7);
            if(turn)name=number69(b,n);
        }else if(j==7){
            mix121(c,x,y,n);
            if(turn)name=number69(b,n);
        }else{
            dial99(c,x,y+7,n,0);
            if(turn)name=number69(b,n);
        }
        TEXT69(c,x+9,y,name);
        if(mask146&(1u<<pos))line69(c,x-2,y,23,7,1);
    }
    finish69(view,c,2,1);
}

static void insdraw97(void *view,void *c,u32 a){
    if(menu_view){menu98(c);return;}
    if(shift_visible==5){
        stamp113(c,idle113,20,100);
        finish69(view,c,2,1);return;
    }
    if(shift_visible>=2){page100(view,c,a,shift_visible);return;}
    u16 cfg=ext_get(a,13);
    u16 tmp146[20];tmp146[13]=cfg;
    unsigned mask146=preview146(view,1,tmp146);
    cfg=tmp146[13];
    int n=(cfg&127)-63,wide=(cfg>>7)&1,mix=(cfg>>8)&127;
    if(n>63)n=63;
    int hz=shift_hz[n<0?-n:n];
    char b[13],*s=b;
    if(n)*s++=n<0?'-':'+';
    int v=wide?hz:hz/10;
    if(v>=1000)*s++='0'+v/1000;
    if(v>=100)*s++='0'+v/100%10;
    if(v>=10)*s++='0'+v/10%10;
    *s++='0'+v%10;
    if(!wide){*s++='.';*s++='0'+hz%10;}
    *s++=' ';*s++='H';*s++='z';*s=0;
    void *focus=(u8 *)view+148;
    int f=((Select)0x40113558)(focus,0)&255;
    int r=((Select)0x40113558)(focus,1)&255;
    int m=((Select)0x40113558)(focus,3)&255;
    dial99(c,24,34,n+64-(n==-63),1);
    switch99(c,50,34,wide);
    bitmap99(c,0x446452a8,77,34);
    mix121(c,102,27,mix);
    TEXT69(c,33,27,"SHFT");
    TEXT69(c,59,27,r?(wide?"x10":"x1"):"RNG");
    char num[4];TEXT69(c,111,27,m?number69(num,mix):"MIX");

    for(unsigned i=0;i<4;i++)if((mask146>>i)&1)line69(c,22+26*i,27,23,7,1);
    /* Signed encoder travel. The exact shift is always shown in Hz. */
    line69(c,24,14,97,1,0);
    for(int i=0;i<=24;i++)line69(c,24+i*4,14,1,i==12?7:i%3?3:5,0);
    int t=72+(n*48+(n<0?-31:31))/63;
    if(n&&! (t-72))t=n<0?71:73;
    for(int j=0;j<4;j++)line69(c,t-j,13-j,1+2*j,1,0);
    TEXT69(c,33,1,wide?"-1500":"-150");
    TEXT69(c,72,1,b);
    TEXT69(c,111,1,wide?"+1500":"+150");
    if(f)line69(c,49,0,47,8,1);
    finish69(view,c,2,1);
}

void fx69_draw(void *view,void *c){
    if(page69(view)==38){
        u32 h=0,a=pulse_target(view,&h);
        if(state97(view,a)||menu_view){insdraw97(view,c,a);return;}
    }else{menu_view=0;shift_visible=0;}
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
    if(!editing&&held98(view)){
        u16 val[8];unsigned mask=view146(view,0,val);
        static const u8 display[]={0,1,2,3,7,0,0,4};
        for(unsigned j=0;j<8;j++)if(mask&(0x9fu&(1u<<j))){
            v[display[j]]=val[j];locks[display[j]]=1;
        }
    }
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
