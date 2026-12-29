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
    static const char *const names[]={"BYPASS","PULSE GATE","FREQ SHIFT","TAPE","REVERSE","DISPERSER","WAVEFOLD","DUB ECHO"};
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
    if(first<2)for(int i=0;i<3;i++)line69(c,120-i,12+i,1+2*i,1,0);
    if(menu_type==6){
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
    if(!v || m<2 || m>7 || m==5)return;
    for(unsigned j=0;j<8;j++){
        int x=24+26*(j%4),y=j<4?27:0,n=knob100(v,j);
        int turn=((Select)0x40113558)((u8 *)view+148,j)&255;
        const char *name=labels100[8*(m>=6?m-3:m-2)+j];
        char b[12];
        if(m==6 && j==0){
            int prev=y+15;
            for(int i=0;i<19;i++){
                int p=(i*(32+n)/24+8)&31;
                int h=y+7+(p<16?p:31-p);
                if(i)pulse_ramp(c,x+i-1,prev,x+i,h);
                prev=h;
            }
            if(turn)name=number69(b,n);
        }else if(m==6 && (j==1||j==5)){
            dial99(c,x,y+7,n,1);
            if(turn)name=number69(b,n-64);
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
