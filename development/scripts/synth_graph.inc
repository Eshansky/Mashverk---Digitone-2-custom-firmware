/* SYN tiles, ColdFire only. Coordinates relative to the 21 x 17 icon. */
#define SL(a,b,u,w) op_line(c,x+(a),y+(b),x+(u),y+(w))
#define SP(a,b) px(c,x+(a),y+(b))
static int shape40(int k,int a){
 a&=255;
 if(!k)return w_sin(a);
 if(k==1)return 64-w_abs(((a+64)&255)-128);
 if(k==2)return 64-a/2;
 return a<128?64:-64;
}
static void osc40(void *c,int x,int y,int k,int v){
 int last=0;
 for(int i=0;i<=20;i++){
  int a=i*255/20,z=0;
  if(k==0){
   int seg=v<42?0:v<84?1:2,span=seg==2?43:42,d=v-42*seg;
   z=(shape40(seg,a)*(span-d)+shape40(seg+1,a)*d)/span;
  }else if(k==1)z=shape40(v,a);
  else if(k==2)z=(chart[32*v+i*31/20]*8-60);
  else if(k==3)z=w_sin((a*wsync342(v)/342)&255);
  else if(k==4)z=w_sin((a*(v+1)/4)&255);
  else if(k==5){
   int u=(w_sin(a)*(64+v*3)/64+64)&255;
   z=64-w_abs(u-128);
  }else if(k==6){
   int u=3+w_sin(a)*3/64;
   z=w_sin((a+v*u/3)&255);
  }else if(k==7)z=w_sin(a)*(127-v*(255-a)/255)/127;
  else if(k==8){
   int cut=15+v*225/127;
   z=w_sin(a<cut?a*128/cut:128+(a-cut)*128/(256-cut));
  }else{
   int u=a*2;
   z=v==0?shape40(1,u):v==1?w_sin(u):v==2?shape40(2,u):2*w_abs(w_sin(u))-64;
  }
  z=z*7/64;
  if(i)SL(i-11,last,i-10,z);
  last=z;
 }
}
static void spec40(void *c,int x,int y,int j,int v){
 if(j==0){
  int seg=v/18,last=0;
  if(seg>6)seg=6;
  int t=v-wsteps[seg],n=wsteps[seg+1]-wsteps[seg];
  for(int i=0;i<=20;i++){
   int b=seg*32+((i*32+10)/20&31);
   int z=(wpreview[b]*(n-t)+wpreview[b+32]*t)/(9*n);
   if(i)SL(i-11,last,i-10,z);
   last=z;
  }
 }else if(j<=2){
  int mid=j==1?(v*14+63)/127-7:0;
  int width=j==2?1+v*9/127:4,last=0;
  for(int i=-10;i<=10;i++){
   int dist=i-mid;
   int h=14*width*width/(width*width+dist*dist)-7;
   if(i>-10)SL(i-1,last,i,h);
   last=h;
  }
  for(int h=-7;h<=3;h+=3)SP(mid,h);
 }else if(j==3){
  int tilt=(v-64)*7/64;
  SL(-10,-tilt,10,tilt);
  SL(-1,1,1,1);SL(-1,-1,1,-1);
  for(int i=-6;i<=6;i+=3)SP(0,i);
 }else if(j==4){
  for(int i=0;i<10;i++){
   int h=1+((i&1)?v:127-v)*13/127;
   SL(i*2-9,-7,i*2-9,h-7);
  }
 }else if(j==5){
  int b=7-14*v/127;
  for(int i=-10;i<=5;i+=5){
   SL(i,7,i+1,7);SL(i+1,7,i+2,b);SL(i+2,b,i+3,b);SL(i+3,b,i+4,7);SL(i+4,7,i+5,7);
  }
 }else if(j==6){
  int z=(v*6+63)/127-3;
  SL(-10,-7,-10,7);
  for(int i=-3;i<=4;i+=7){
   SL(i+z,-7,i+z,4);SP(i,7);SP(i,6);
  }
 }else{
  int last=0;
  for(int i=0;i<=20;i++){
   int h=w_sin(i*256/20)*v*7/(127*64);
   if(i)SL(i-11,last,i-10,h);
   last=h;
  }
 }
}
static int czshape40(int w,int t,int d){
 int a=128-125*d/127,u=t;
 if(w==0)u=t<a?t*128/a:128+(t-a)*128/(256-a);
 if(w==1){int h=t%128;u=(t&128)+(h<a?h*128/a:128);}
 if(w==2){u=t*256/(256-243*d/127);if(u>256)u=256;}
 if(w==3)u=t+(t<128?t:256-t)*d/127;
 if(w==4){int g=t<13?t*128/13:t<128?128+(t-13)*128/115:256;u=t+(g-t)*d/127;}
 if(w<5)return -w_sin((u+64)&255);
 int win=w==5?256-t:w==6?256-2*w_abs(t-128):t<128?256:2*(256-t);
 return (64-w_sin(((127+15*d)*t/127+64)&255))*win/256-64;
}
static void czcell40(void *c,void *view,int x,int y,int j,int v,const int *row){
 if(j<=1||j==8||j==9){
  int w=j<2?v:czread(view,j-8),d=j<2?88:v,last=0;
  int both=czpair[2*w]!=czpair[2*w+1];
  for(int i=0;i<=20;i++){
   int half=both&&i>=10;
   int t=both?(i-half*10)*255/10:i*255/20;
   int z=czshape40(czpair[2*w+half],t,d)*7/64;
   if(i)SL(i-11,last,i-10,z);
   last=z;
  }
 }else if(j==2||j==3){
  static const char *const modes[]={"A","B","A+A","A+B","OFF","RING","NOIS"};
  label25(c,x,y-3,modes[v+(j==3?4:0)]);
  SL(-10,-7,10,-7);SL(-10,7,10,7);
 }else if(j==4||j==5)dr_icon(c,x,y,0,0,(j==4?40:28)+v);
 else if(j==6)dial25(c,x-9,y-8,(v*127+60)/120,1);
 else if(j==7)dial25(c,x-9,y-8,v,0);
 else if(j==10||j==11)dr_icon(c,x,y,0,15,v);
 else if(j==12||j==13)switch25(c,x-9,y-8,v);
 else if(j<16){
  for(int a=1;a<=6;a++){
   int h=a==v?6:1;
   SL(a*3-11,-h,a*3-11,h);SL(a*3-10,-h,a*3-10,h);
  }
 }else if(j&4)dr_icon(c,x,y,0,15,(v*127+49)/99);
 else{
  /* The upper row shows the transition to the level directly below. */
  int i=j&3,start=i?row[i+3]:0;
  if(j>=32)start=(i&1)?row[i+3]:czread(view,i?31:23);
  int a=start*14/99-7,b=row[i+4]*14/99-7,end=8-v*16/99;
  SL(-10,a,end,b);SL(end,b,10,b);
  for(int h=-7;h<=7;h+=3)SP(end,h);
  SL(end-1,b,end+1,b);SL(end,b-1,end,b+1);
 }
}
static void syn40(void *c,void *view,int x,int y,int kind,int j,const int *row){
 int v=row[j&7];
 if(kind==5){czcell40(c,view,x,y,j,v,row);return;}
 if(kind==4){
  if(j==0||j==4||j==9)dr_icon(c,x,y,0,0,v);
  else if(j==3||j==7||j==10)dr_icon(c,x,y,0,15,v);
  else if(j==1||j==5){
   int e=-8+v*16/127;
   SL(-10,-6,-10,6);SL(-10,6,e,6);SL(e,6,e,-6);SL(e,-6,10,-6);
  }else if(j==2||j==6){
   int e=v*8/127;
   SL(-10,6,e,6);SL(e,6,e,-6);SL(e,-6,10,-6);
   for(int a=-6;a<=6;a+=3)SP(-e,a);
   SL(-e,0,e,0);
  }else if(j==8)osc40(c,x,y,2,v);
  else if(j==12)switch25(c,x-9,y-8,v);
  else if(j==14||j==15)dr_icon(c,x,y,0,j==14?9:8,v);
  else dial25(c,x-9,y-8,v,0);
  return;
 }
 if(kind==6){
  if(!j||j==7||j==15)dr_icon(c,x,y,0,j?15:0,v);
  else if(j==1||j==10)osc40(c,x,y,1,v);
  else if(j==2)osc40(c,x,y,8,v);
  else if(j==3||j==14)osc40(c,x,y,5,v);
  else if(j==8)osc40(c,x,y,4,v);
  else if(j==11)switch25(c,x-9,y-8,v);
  else if(j==12||j==13)osc40(c,x,y,j==12?6:7,v);
  else dial25(c,x-9,y-8,v,j==4||j==9);
  return;
 }
 if(j<8)spec40(c,x,y,j,v);
 else if(j==8||j==15)dr_icon(c,x,y,0,0,(v+6400)/100);
 else if(j==7||j==10||j==14)dr_icon(c,x,y,0,15,v);
 else if(j==11)dr_icon(c,x,y,0,8,v);
 else if(j==9||j==12)osc40(c,x,y,j==9?3:0,v);
 else if(j==16||j==17||j==19)osc40(c,x,y,j==16?9:j==17?5:8,v);
 else dial25(c,x-9,y-8,v,j==18);
}
#undef SL
#undef SP
