
static int czread(void *view,int j){
 u8 flag;
 return czdecode(j,(GET_VALUE(view,czids[j],&flag)>>8)&127);
}
static void czplot(void *c,void *view,int page,int *v){
 if(page<2){
  for(int n=0;n<2;n++){
   int k=page?czread(view,n):v[n],d=page?v[n]:czread(view,8+n);
   int level=page?v[n+2]:czread(view,10+n),last=26;
   for(int i=0;i<48;i++){
    int t=i%24*256/24,w=czpair[2*k+i/24],u=t;
    int a=128-125*d/127;
    if(w==0)u=t<a?t*128/a:128+(t-a)*128/(256-a);
    if(w==1){int h=t%128;u=(t&128)+(h<a?h*128/a:128);}
    if(w==2){u=t*256/(256-243*d/127);if(u>256)u=256;}
    if(w==3)u=t+(t<128?t:256-t)*d/127;
    if(w==4){int g=t<13?t*128/13:t<128?128+(t-13)*128/115:256;u=t+(g-t)*d/127;}
    int z=-w_sin((u+64)&255);
    if(w>=5){
     int win=w==5?256-t:w==6?256-2*w_abs(t-128):t<128?256:2*(256-t);
     z=(64-w_sin(((127+15*d)*t/127+64)&255))*win/256-64;
    }
    int x=27+n*50+i,y=26+z*level/(127*8);
    if(i){op_line(c,x-1,last,x,y);}last=y;
   }
  }
  return;
 }
 for(int n=0;n<2;n++){
  if(page!=4&&page!=2+n)continue;
  int x=27+(page==4?50*n:0),width=page==4?47:97,last=18,sus=czread(view,14+n);
  int rate[6],level[6],sum=0,elapsed=0;
  for(int i=0;i<6;i++){
   int j=i<4?16+n*8+i:32+n*2+i-4;
   rate[i]=15+(99-czread(view,j));sum+=rate[i];
   level[i]=czread(view,j+4);
  }
  int prev=x;
  for(int i=0;i<6;i++){
   elapsed+=rate[i];
   int end=x+elapsed*width/sum,y=18+level[i]*15/99;
   op_line(c,prev,last,end,y);
   if(i+1==sus)for(int k=18;k<35;k+=3)px(c,end,k);
   if((page==4)==(i>=4)){point25(c,end-3,plot25(y));}
   prev=end;last=y;
  }
 }
}
