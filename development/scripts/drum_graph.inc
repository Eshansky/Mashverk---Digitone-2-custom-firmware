/* PixelLab: 21 x 17 pixels above the stock caption, no redraw timer. */
static void sprite57(void *c,int x,int y,int k,int value){
    const unsigned char *src=px_bank57[px_map57[k][(unsigned)value&127]];
    for(int r=0;r<17;r++){
        u32 bits=((u32)src[0]<<16)|((u32)src[1]<<8)|src[2];
        src+=3;
        for(int i=0;bits;i++,bits=(bits<<1)&0xffffffu)
            if(bits&0x800000u)px(c,x-10+i,y+8-r);
    }
}
/* Each icon has 21 x 17 pixels above the native 7px caption. */
static void dr_ring(void *c,int x,int y,int r){
 int b=r;
 for(int a=0;a<=b;a++){
  if(a*a+b*b>r*r+b)b--;
  for(int s=-1;s<=1;s+=2)for(int t=-1;t<=1;t+=2){
    px(c,x+s*a,y+t*b);px(c,x+s*b,y+t*a);
  }
 }
}
static void dr_icon(void *c,int x,int y,int d,int j,int v){
 #define DL(a,b,u,w) op_line(c,x+(a),y-(b),x+(u),y-(w))
 #define DP(a,b) px(c,x+(a),y-(b))
 int n=(12*v+63)/127;
 /* DN2 OS 1.11 draw callbacks at record +32. Final argument selects
    the normal upright widget for both rows. */
 if(j==0||j==2||j==4||j==8||j==9||j==13||j==14||j==15){
  int left=x-9,base=y-8;
  if(j==0&&(v<4||v>124)){
   /* WaveTone covers -60..60. Clip the source rectangle at either
      edge of the same stock pitch strip for our wider tuning range. */
   int skip=v<4?4-v:0,src=v<4?0:v-4;
   int width=19-skip-(v>124?v-124:0);
   bitmap25(c,0x44646fd0,left-1,base+1);
   ((void(*)(void*,u32,int,int,int,int,int,int))0x40115974u)
       (c,0x44647630,left+skip,base+6,src,0,width,5);
   return;
  }
  u32 fn=j==0?0x400bd30au:j==8?0x400c0970u:j==14?0x400bbf86u:
         j==15?0x400c08fcu:0x400bc884u;
  ((void(*)(int,int,void*,int,int,int))fn)(0,v<<8,c,left,base,0);
  return;
 }
 if(j==1){
  int m=(v*3+63)/127;
  if(!d){
   dr_ring(c,x,y+1,m==1?5:m==2?4:6);dr_ring(c,x,y+1,m==2?1:m==3?4:m==1?3:2);
   DL(-8,5,-5,2);DL(8,5,5,2);
  }else if(d==1){
   if(m==1){
    for(int i=-2;i<=2;i++)DL(i*2,i?1:-2,i*4,-7+w_abs(i));
    DL(-6,3,6,3);DL(-6,4,6,4);
   }else{
    DL(-8,-7,4,0);DL(8,-7,-4,0);
    DL(-9,-1,9,-1);DL(-9,5-m,9,5-m);
    for(int a=-9;a<=9;a+=18)DL(a,-1,a,5-m);
    if(!m)for(int i=-6;i<=6;i+=4)DL(i,1,i,3);
   }
  }else{
   DL(0,-7,0,5);
   for(int i=0;i<(m==2?1:2);i++){
    int h=i?1:m==1?-6:-3,r=m==3?6:10;
    DL(-r,h+3,0,h);DL(0,h,r,h+3);DL(-r,h+3,r,h+3);
   }
  }
  for(int i=0;i<4;i++)DL(i*5-9,8,i*5-9+(m==i?3:0),8);
 }else if(j==3){
  int last=0;
  for(int i=0;i<=19;i++){
   int z=5-(n*(19-i)*(19-i)*(19-i)+3429)/6859;
   if(i)DL(i-11,last,i-10,z);
   last=z;
  }
  for(int a=4-n;a<=6-n;a++)DL(-10,a,-8,a);
 }else if(j==5&&d==2){
  for(int a=-1;a<=1;a+=2)for(int i=0;i<3;i++){
   int u=a*(1+i+(n*i+2)/4);DL(u,-6+i,u,6-i);
  }
 }else if(j==5||j==6){
  for(int l=0;l<=(j==6);l++){
   int last=0;
   for(int i=0;i<=20;i++){
    int s=w_sin((i*(l?192+v*3:256)/20)&255);
    int z=j==6?(l?4:-4)-3*s/64:-s*(6+n)/(64+w_abs(s)*n/6);
    if(i)DL(i-11,last,i-10,z);
    last=z;
   }
  }
 }else if(j==7){
  for(int i=0;i<7;i++){
   int a=3+i,b=6-i*2;
   if(i<(v*7+63)/127){DL(-a,b,a,b);}else{DP(-a,b);DP(a,b);}
  }
 }else if(j==10||j==11){
  int z=(v*14+63)/127-7,h=j==10?-6:6;
  DL(-10,h,z-3,h);DL(z-3,h,z+3,-h);DL(z+3,-h,10,-h);
  for(int i=-1;i<=1;i++)DL(z-1,i,z+1,i);
 }else{
  DL(-10,5,-4,5);DL(-4,5,-1,5-n);DL(-1,5-n,2,7);DL(2,7,4,5);DL(4,5,9,5);
 }
 #undef DP
 #undef DL
}

/* Drum TYPE shares the 15-pixel vertical span of TUNE and DEC. */
static void dr_type61(void *c,int x,int y,const char *s){
    label25(c,x,y-2,s);
    for(int dir=-1;dir<=1;dir+=2){
        op_line(c,x-10,y+dir*7,x+10,y+dir*7);
        op_line(c,x+dir*11,y-6,x+dir*11,y+6);
    }
}
static void dr_click61(void *c,int x,int y,int v){
    int h=(v*14+63)/127,hi=y+(h+1)/2,lo=y-h/2;
    op_line(c,x-8,y,x-8,hi);
    op_line(c,x-8,hi,x-5,hi);
    op_line(c,x-5,hi,x-5,lo);
    op_line(c,x-5,lo,x,lo);
    op_line(c,x,lo,x,y);
    op_line(c,x,y,x+8,y);
}
static void dr_snap61(void *c,int x,int y,int v){
    px(c,x,y);
    if(!v)return;
    int r=1+(v*7+63)/127,d=(r*3+2)/4;
    for(int a=-1;a<=1;a+=2){
        op_line(c,x+a*((r+1)/2),y,x+a*r,y);
        op_line(c,x,y+a*((r+1)/2),x,y+a*r);
        for(int b=-1;b<=1;b+=2)
            for(int i=1+d/2;i<=d;i++)px(c,x+a*i,y+b*i);
    }
}
/* SYN 2 C+D. Low frequencies on the left. Both independent corners
   stay visible even when the pass bands no longer overlap. */
static void dr_band63(void *c,int lp,int hp,int meter){
    int l=74,r=meter?96:122,w=r-l-4;
    int a=l+2+(hp*w+63)/127,b=l+2+(lp*w+63)/127;
    for(int x=l;x<=r;x++){
        int p=2*(x-a),q=2*(b-x),h=7+(p<q?p:q);
        if(h>14)h=14;
        if(h<0)h=0;
        if(x>l){
            int prev=7+(p-2<q+2?p-2:q+2);
            if(prev<0)prev=0;
            if(prev>14)prev=14;
            op_line(c,x-1,36+prev,x,36+h);
        }
        if(!(x&1))for(int k=2+(x&2);k<h-1;k+=4)px(c,x,36+k);
    }
    for(int k=-1;k<=1;k++){
        px(c,a+k,35);px(c,b+k,51);
    }
    px(c,a,36);px(c,b,50);
}
