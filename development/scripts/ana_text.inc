static inline int andecode(int j,int word){
 if(!j)return ((word*100+128)>>8)-6400;
 int x=(word>>8)&127;
 int n=anspan[j];if(x>n)x=n;
 return (x*antop[j]+n/2)/n;
}
static void antext(int j,int x,char *d){
 static const char *const sub[]={"-1","-2","P-2"};
 static const char *const shape[]={"TRI","SIN","SQR","S+H"};
 static const char *const chorus[]={"OFF","I","II","I+II"};
 const char *s=0;
 if(j==20){
  if(x==64)s="WHT";
  else if(x==0)s="BRN";
  else if(x==32)s="PNK";
  else if(x==96)s="BLU";
  else if(x==127)s="VIO";
  else {if(x<64){*d++='-';x=64-x;}else{*d++='+';x-=64;}}
 }
 if(j==5)s=sub[x];
 if(j==1&&!x)s="OFF";
 if(j==8)s=shape[x];
 if(j==14)s=chorus[x];
 if(s){while(*s)*d++=*s++;*d=0;return;}
 if(j==0){
  if(x<0){*d++='-';x=-x;}
  if(x>=1000)*d++='0'+x/1000;
  *d++='0'+x/100%10;*d++='.';*d++='0'+x/10%10;*d++='0'+x%10;*d=0;return;
 }
 if(j==1){
  if(x<26){
   x=(500*x+63)/127;
   *d++='0'+x/10;*d++='.';*d++='0'+x%10;*d++='%';*d=0;return;
  }
  x=(50*x+63)/127;
  if(x>9)*d++='0'+x/10;
  *d++='0'+x%10;*d++='%';*d=0;return;
 }
 if(j==7){
  x=anrate[x];
  if(x>=1000)*d++='0'+x/1000;
  *d++='0'+x/100%10;*d++='.';*d++='0'+x/10%10;*d++='0'+x%10;*d=0;return;
 }
 if(x>=10000)*d++='0'+x/10000;
 if(x>=1000)*d++='0'+x/1000%10;
 if(x>=100)*d++='0'+x/100%10;
 if(x>=10)*d++='0'+x/10%10;
 *d++='0'+x%10;*d=0;
}
