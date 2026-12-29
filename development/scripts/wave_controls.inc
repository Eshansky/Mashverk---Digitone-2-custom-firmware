static int wvalue(int j,int word){
    if(j==8||j==15)return ((word*100+128)>>8)-6400;
    int x=(word>>8)&127;
    if(j==24)x=(3*x+50)/100;
    int max=j==23?1:(j==16||j==24?3:127);
    return x>max?max:x;
}
static void wtext(int j,int x,char *d){
    static const char *const folds[]={"TRI","SIN","WRAP","RECT"};
    static const char *const modes[]={"OFF","LP","LPG","VCA"};
    const char *s=0;
    if(j==16)s=folds[x];
    if(j==24)s=modes[x];
    if(j==23)s=x?"PRE":"POST";
    if(!j)for(int k=0;k<8;k++)if(x==wsteps[k]){s=wbase[k];break;}
    if(j==12)s=x==0?"SIN":x==42?"TRI":x==84?"SAW":x==127?"SQR":0;
    if(s){while(*s)*d++=*s++;*d=0;return;}
    if(j==8||j==15){
        if(x<0){*d++='-';x=-x;}
        if(x>=1000)*d++='0'+x/1000;
        *d++='0'+x/100%10;*d++='.';*d++='0'+x/10%10;*d++='0'+x%10;*d=0;return;
    }
    if(j==9){
        int n=(wsync342(x)*100+171)/342;
        *d++='0'+n/100;*d++='.';*d++='0'+n/10%10;*d++='0'+n%10;*d=0;return;
    }
    if(j==3||j==4||j==18||j==19){
        x-=64;
        if(x<0){*d++='-';x=-x;}else if(x)*d++='+';
    }
    if(x>=100)*d++='0'+x/100;
    if(x>=10)*d++='0'+x/10%10;
    *d++='0'+x%10;*d=0;
}
