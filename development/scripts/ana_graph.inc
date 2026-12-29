/* Reference saw + pulse through the oscillator modulation stages. */
static void anmodplot(void *c,const int *v){
 int last=26,prev=0;
 for(int k=0;k<98;k++){
  int p=(k*8+(k<49?1:-1)*k*v[2]/54+prev*v[3]/260+2048)&255;
  int saw=p/2-64,tri=64-w_abs(p-128),bent=saw+(4096-saw*saw)/80;
  int skew=p<64?p*2-64:64-(p-64)*2/3;
  int a=v[0],z;
  if(a<32)z=saw+(bent-saw)*a/32;
  else if(a<64)z=bent+(tri-bent)*(a-32)/32;
  else if(a<96)z=tri+(skew-tri)*(a-64)/32;
  else z=skew-(skew+saw)*(a-96)/31;
  int pulse=p<96?-64:64;
  int mix=(z*2+pulse)/3;
  z=mix+(z*pulse/64-mix)*v[1]/127;
  prev=z;
  z+=((k*47%31)-15)*(v[5]-64)/80;
  if(k<20)z+=z*v[6]*(20-k)/2540;
  z=z*(127+v[4]*4)/127;
  z=64-w_abs(((z+1088)&255)-128);
  int y=26+z/8;
  if(k)op_line(c,26+k,last,27+k,y);
  last=y;
 }
}

static void anplot(void *c,int page,const int *v){
 if(page==2){anmodplot(c,v);return;}
 int last=26;
 for(int i=0;i<98;i++){
  int y=26;
  if(!page){
   int p=i%24,d=1+11*v[1]/127;
   int sub=(v[5]==0?i%48<24:i<(v[5]==1?48:24))?v[4]:-v[4];
   int signal=(p*2-23)*v[2]/23-(v[1]?(p<d?1:-1)*v[3]:0)+sub+((i*73%31)-15)*v[6]/15;
   y+=signal*8/380;
  }else{
   int p=i*2%98;
   int z=v[1]==0?48-2*w_abs(p-49):v[1]==1?w_sin(p*256/98):v[1]==2?(p<49?50:-50):((i/12*47)%101)-50;
   int fade=v[4]*72/127;
   if(i<fade)z=z*i/fade;
   y+=z/8;
  }
  if(y<18)y=18;
  if(y>34)y=34;
  if(i){op_line(c,26+i,last,27+i,y);}last=y;
 }
}
