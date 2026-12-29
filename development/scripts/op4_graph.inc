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
