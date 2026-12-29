static void miplot(void *c,int page,const int *v){
 for(int i=0;i<2;i++){
  int j=4*i;
  if(page&&i)break;
  int last=26;
  for(int k=0;k<46;k++){
   int u=k%23, y=v[j+1]==0?10-w_abs(2*u-22):v[j+1]==1?u-11+(10-w_abs(2*u-22))/2:v[j+1]==2?u-11:u<(1+10*v[j+2]/127)?-10:10;
   y=26+y*v[j+3]/200;
   if(k)op_line(c,27+51*i+k-1,last,27+51*i+k,y);
   last=y;
  }
 }
 if(page)for(int k=0;k<46;k++){
  int h=(1+(k*71%11))*v[4]/190;
  op_line(c,78+k,26-h,78+k,26+h);
 }
}
#undef px
#undef op_line
