#undef px
#undef op_line
/* Digitone's ARP step widgets, 0x40018b4a. Offsets are signed semitones.
   Keep the positions stable when DIR changes, including random playback. */
static void step27(void *c,int x,int y,int oct){
    ((void(*)(void *,int,int,int,int,int))(oct?0x40114842u:0x40114510u))
        (c,x-2,y-2,x+2,y+2,1);
}
static int offset27(int delta,int extent){
    if(!delta)return 0;
    int dy=(w_abs(delta)*6+extent/2)/extent;
    if(dy<1)dy=1;
    return delta<0?-dy:dy;
}
static void ch_arp(void *c,const int *v){
    int active=v[3],extent=6;
    for(int i=0;i<active;i++){
        int n=w_abs(v[i]-64);
        if(n>extent)extent=n;
    }
    for(int i=0;i<3;i++){
        int x=33+26*i,n=v[i]-64;
        for(int dx=-10;dx<=10;dx+=5)if(dx)px(c,x+dx,43);
        if(i<active){
            int y=43+offset27(n,extent);
            if(w_abs(y-43)>2)op_line(c,x,43,x,y+(n<0?3:-3));
            step27(c,x,y,n%12==0);
        }else op_line(c,x-1,43,x+1,43);
    }
    /* LEN includes the root, whose pitch is always the dotted zero line. */
    char len[2]={'1'+active,0};
    OP_LABEL(c,111,41,len);
}
static void ch_macro27(void *c,const int *v){
    for(int i=0;i<4;i++){
        int x=23+i*26,val=v[i];
        if(v[4]==1||v[4]==2){
            int edge=x+(20*(127+7*val)+1016)/2032;
            op_line(c,x,37,x,49);op_line(c,x,49,edge,49);
            op_line(c,edge,49,edge,37);op_line(c,edge,37,x+20,37);
        }else if(v[4]==3){
            int s=val-64,dy=(w_abs(s)*5+31)/63;
            if(s&&!dy)dy=1;
            int y=43+(s<0?-dy:dy);
            for(int j=0;j<=20;j+=4)px(c,x+j,43);
            op_line(c,x+2,y,x+18,y);
            op_line(c,x+2,y+1,x+18,y+1);
            if(dy>=3)op_line(c,x+10,43,x+10,y);
        }else{
            unsigned state=0x5a35u;
            int prev=43;
            for(int j=0;j<=20;j++){
                state=(state>>1)^((state&1)?0xb400u:0u);
                int y=43+(((int)(state&15)-7)*val)/144;
                if(j)op_line(c,x+j-1,prev,x+j,y);
                prev=y;
            }
        }
    }
}
static void ch_wave27(void *c,const int *v){
 for(int i=0;i<4;i++){
  int x=25+i*25,k=(v[i]*7+63)/127,y=36+chart[k*32]*14/15;
  for(int j=0;j<21;j++){
   int z=36+chart[k*32+j*31/20]*14/15;
   op_line(c,x+j,y,x+j,z);y=z;
  }
 }
}
static void chplot(void *c,int page,int *v){
#undef px
#undef op_line
#define px(c,x,y) px(c,(x)-3,plot25(y))
#define op_line(c,x,y,X,Y) op_line(c,(x)-3,plot25(y),(X)-3,plot25(Y))
 if(!page){
  for(int n=0;n<2;n++){
   int a=27+50*n,y=19+14*v[n*4+3]/127,w=2+10*v[n*4+1]/127;
   for(int i=0;i<2;i++,a+=24){
    op_line(c,a,19,a,y);op_line(c,a,y,a+w,y);op_line(c,a+w,y,a+w,19);op_line(c,a+w,19,a+23,19);
   }
  }
 }else if(page==1){
  int y=19+chart[v[0]*32]*14/15;
  for(int i=0;i<75;i++){
   int z=19+chart[v[0]*32+i*32/75]*14/15;
   op_line(c,27+i,y,27+i,z);y=z;
  }
  for(int i=0;i<20;i++){
   int k=((i*53+i*i*7)%17)*v[7]/290;
   op_line(c,105+i,26-k,105+i,26+k);
  }
 }else if(page==2){
  ch_arp(c,v);
 }else if(v[4])ch_macro27(c,v);
 else ch_wave27(c,v);
}
