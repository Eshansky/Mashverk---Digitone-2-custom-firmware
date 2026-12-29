static void line69(void *,int,int,int,int,int);
static const char *number69(char *,int);
#define STR136(c,x,y,v) ((void (*)(void *,u32,int,int,int,int,const char *,const char *,...))0x40115668u)(c,0x40291760u,x,y,1,0,0,"%s",v)
static void src_draw136(void *c,int n,int lock){
    char s[6]={'T',0,0,0};number69(s+1,n);
    STR136(c,59,0,"SRC");
    line69(c,50,7,19,1,0);line69(c,50,23,19,1,0);
    line69(c,49,8,1,15,0);line69(c,69,8,1,15,0);
    STR136(c,59,13,n?s:"ENV");
    if(lock)line69(c,49,0,21,8,1);
}
/* Use the same physical columns and the same focus, numeric and lock cells as FLTR.
   All graph pixels fit in one 32-bit canvas word per screen column. */
static inline void set137(u32 *p,int step,int x,int y){p[x*step]|=0x80000000u>>(y-32);}
static void mark137(u32 *p,int step,int x,int y){
    u32 bit=0x80000000u>>(y-32),edge=(bit<<1)|(bit>>1),solid=edge|bit;
    p[(x-1)*step]|=solid;p[(x+1)*step]|=solid;
    p[x*step]=(p[x*step]|edge)&~bit;
}
static void segment137(u32 *p,int step,int start,int end,int h,int up){
    int dx=end-start,x=start,y=up?35:35+h,dy=up?1:-1,err=dx-h;
    for(;;){
        set137(p,step,x,y);
        if(x==end && y==(up?35+h:35))return;
        int e=2*err;
        if(e>-h){err-=h;++x;}
        if(e<dx){err+=dx;y+=dy;}
    }
}
static void follow_draw136(void *c,const int *a,int src){
    u32 *o=c;int step=o[3];
    if(!o[4]||o[1]!=128||o[2]<54||step!=2)return;
    u32 *p=(u32 *)o[4]+1;
    int atk=((unsigned)a[0]>>8)&127,hold=((unsigned)a[1]>>8)&127;
    int sns=((unsigned)a[2]>>8)&127,rel=((unsigned)a[3]>>8)&127;
    /* AHR time diagram with a fixed minimum separation between handles.
       Scale the three segments together and leave room for a silent tail. */
    int sum=atk+hold+rel+48;
    int a1=29+(62*atk+sum/2)/sum;
    int a2=a1+10+(62*hold+sum/2)/sum;
    int a3=a2+6+(62*rel+sum/2)/sum;
    int h=5+((sns*11)>>7);
    for(int i=0;i<2;++i){
        int x=i?a2:a1;
        for(int yy=35;yy<=51;yy+=2)set137(p,step,x,yy);
    }
    segment137(p,step,23,a1,h,1);
    for(int x=a1;x<=a2;x++)set137(p,step,x,35+h);
    segment137(p,step,a2,a3,h,0);
    for(int x=a3;x<=109;x++)set137(p,step,x,35);
    mark137(p,step,23,35);mark137(p,step,a1,35+h);
    mark137(p,step,a2,35+h);mark137(p,step,a3,35);
    /* Meter is the input peak, not a second gain knob. */
    volatile FDisplay137 *m=FD137;
    u32 now=T137,peak=age136<32?peaks136[src-1]:0;
    if(m->source==(u32)src && now-m->at<225u && m->peak>peak)peak=m->peak;
    u32 height=bars137(peak);
    m->source=src;m->at=now;m->stamp=X136->stamp;m->deadline=now;m->height=height;m->peak=0;m->shown=1;
    for(int y=35;y<=50;y++){set137(p,step,114,y);set137(p,step,122,y);}
    for(int x=115;x<122;x++){set137(p,step,x,34);set137(p,step,x,51);}
    for(unsigned j=0;j<height;j++)for(int x=116;x<=120;x++)set137(p,step,x,36+j*2);
}
