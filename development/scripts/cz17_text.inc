static inline int czdecode(int j,int x){
 int n=czspan[j];x-=czlo[j];if(x<0)x=0;if(x>n)x=n;
 return (x*cztop[j]+n/2)/n;
}
static void cztext(int j,int x,char *d){
 static const char *const shapes[]={"SAW","SQR","PLS","DBL","SP","RS1","RS2","RS3"};
 static const char *const lines[]={"A","B","A+A","A+B"};
 static const char *const mods[]={"OFF","RING","NOIS"};
 const char *s=0;
 if(j<2){
  if(x<8)s=shapes[x];
  else{*d++='1'+czpair[x*2];*d++='+';*d++='1'+czpair[x*2+1];*d=0;return;}
 }
 if(j==2)s=lines[x];
 if(j==3)s=mods[x];
 if(j==12||j==13)s=x?"ON":"OFF";
 if((j==14||j==15)&&!x)s="OFF";
 if(s){while(*s)*d++=*s++;*d=0;return;}
 if(j>=4&&j<=6){
  x-=cztop[j]/2;
  if(x<0){*d++='-';x=-x;}else if(x)*d++='+';
 }
 if(x>=100)*d++='0'+x/100;
 if(x>=10)*d++='0'+x/10%10;
 *d++='0'+x%10;*d=0;
}
