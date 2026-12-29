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
