static inline int chdecode(int j,int x){
 int n=chspan[j];if(x>n)x=n;
 return (x*chtop[j]+n/2)/n;
}
static inline int chpitch(int j,int dest){
 return j==0||j==4||j==9||(j>=16&&j<=18)||(j>=24&&j<=27&&dest==3);
}
static inline int chtext(int j,int x,int dest,char *d){
 static const char *const wave[]={"TRI","SIN","SAW","REED","BELL","RECT","WIRE","GRID"};
 static const char *const dir[]={"UP","DOWN","PING","RAND"};
 static const char *const target[]={"WAVE","DUT1","DUT2","PTCH","NOIS"};
 static const char *const speed[]={"/4","/2","x1","x2","x4"};
 static const char *const mode[]={"LOOP","ONCE","PING","RAND"};
 const char *s=0;
 int st=j>=24&&j<28;
 if(j==8)s=wave[x];
 if(st&&!dest)s=wave[(x*7+63)/127];
 if(j==12)s=x?"15b":"7b";
 if(j==14&&x==127)s="HOLD";
 if(j==19)x++;
 if(j==21)s=dir[x];
 if(j==28)s=target[x];
 if(j==29)s=speed[x];
 if(j==30)s=mode[x];
 if(s){while(*s)*d++=*s++;*d=0;return 0;}
 if(chpitch(j,dest)){
  x-=64;
  if(x<0){*d++='-';x=-x;}else if(x)*d++='+';
 }
 int duty=j==1||j==5||(st&&(dest==1||dest==2));
 if(duty)x=(6350+350*x+508)/1016;
 int decimal=j==20;
 if(decimal)x=chrate[x];
 if(x>=100)*d++='0'+x/100;
 if(x>=10||decimal)*d++='0'+x/10%10;
 if(decimal)*d++='.';
 *d++='0'+x%10;
 if(duty)*d++='%';
 *d=0;return 0;
}
