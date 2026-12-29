static void scplot(void *c,int page,const int *v){
 int last=26;
 for(int i=0;i<98;i++){
  int x=page?(i*(v[0]+1)*64/97)&255:i*256/97;
  if(!page)x+=x*(256-x)*(v[2]-64)/16384;
  int w=v[page?2:1],z=w==0?w_sin(x):w==1?64-w_abs(((x+64)&255)-128):w==2?64-x/2:x<128?64:-64;
  if(!page){
   int u=z+(z*6+v[4]-64)*v[3]/127;
   u=64-w_abs(((u+64)&255)-128);
   u+=u*(4096-u*u)*v[5]/1040384;
   z=(z*(127-v[6])+u*v[6])/127;
  }
  int y=26-z/8;
  if(i)op_line(c,26+i,last,27+i,y);
  last=y;
 }
}
#undef px
#undef op_line
