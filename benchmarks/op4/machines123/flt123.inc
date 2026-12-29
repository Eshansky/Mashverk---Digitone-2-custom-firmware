static int flt123(void *view,void *c){
    u32 *vt=*(u32 **)view;
    if(page69(view)!=12)return 0;
    int r=((Select)vt[188/4])(view,4);
    if(r<393||r>399)return 0;
    unsigned k=(r-393)/3;
    static const char *const names[]={"MORF","SIZE","RES","FREQ","INT","RES","FREQ","RES","DRV"};
    int v[8];
    for(int i=0;i<8;i++){
        u8 lock=0;
        int x=33+26*(i&3),y=i<4?27:0;
        int id=i<4?45+i:i==7?49:r+i-4;
        v[i]=(((Get)0x4006538e)(view,id,&lock)>>8)&127;
        char b[12];const char *s=i<4?(i==0?"ATK":i==1?"DEC":i==2?"SUS":"REL"):i==7?"ENV":names[3*k+i-4];
        if(((Select)0x40113558)((u8 *)view+148,i)&255)s=number69(b,v[i]-((i==7||(!k&&i==5))?64:0));
        TEXT69(c,x,y,s);
        if(lock)line69(c,x-12,y,25,7,1);
    }
    int a=25+v[0]/6,d=a+4+v[1]/6,s=36+v[2]*13/127,h=119-v[3]/6;
    pulse_ramp(c,23,36,a,49);pulse_ramp(c,a,49,d,s);
    pulse_ramp(c,d,s,h,s);pulse_ramp(c,h,s,121,36);
    for(int i=4;i<=7;i++){
        int x=24+26*(i-4);
        if(k==0&&i==4){
            static const char *const vowel[]={"A","A>E","E","E>I","I","I>O","O","O>U","U"};
            framed100(c,x,0,vowel[(8*v[i]+63)/127]);
        }else if(k==1&&i==5){
            int n=(v[i]*240+63)/127;
            char p[6],*t=p;
            if(n>=100)*t++='0'+n/100;
            *t++='0'+n/10%10;*t++='.';*t++='0'+n%10;*t=0;
            framed100(c,x,0,p);
        }else dial99(c,x,7,v[i],i==7||(!k&&i==5));
    }
    finish69(view,c,2,0);return 1;
}
