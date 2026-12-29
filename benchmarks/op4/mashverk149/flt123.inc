/* The native Multimode frame spans x=21..71 and y=7..23, corners clear.
   Use the same height, pitch and inner margins for all three filters. */
static void peaks134(void *c,int dual,int *v){
    int center[3],start=dual?21:47,count=dual?2:3;
    box73(c,start,7,98-start,17);
    if(dual){
        center[0]=25+(v[4]*68+77)/155;
        center[1]=25+(v[4]*68+(v[5]*28*68+63)/127+77)/155;
    }else{
        static const u8 form[][3]={{65,72,91},{55,82,88},{44,86,92},{56,66,87},{45,60,86}};
        int q=v[4]*4,idx=q/127;if(idx>3)idx=3;
        int t=q-127*idx;
        for(int i=0;i<3;i++){
            int f=(form[idx][i]*(127-t)+form[idx+1][i]*t+63)/127;
            center[i]=50+(f*32+(64-v[5])*7-30*32+28)/56;
        }
    }
    int last=0,w=2+(127-v[6])*(dual?6:4)/127;
    int amp=5+(v[6]*6+63)/127;
    for(int x=start+1;x<=96;x++){
        int h=0;
        for(int j=0;j<count;j++){
            int d=x-center[j],a=(amp-(dual?0:j))*w*w;
            int b=w*w+2*d*d;
            int peak=(a+b/2)/b;
            if(peak>h)h=peak;
        }
        if(x>start+1)pulse_ramp(c,x-1,last,x,10+h);
        last=10+h;
    }
}
static void acid134(void *c,int freq,int res){
    box73(c,21,7,51,17);
    int peak=27+(freq*36+63)/127,rise=(res*6+63)/127,last=0;
    for(int x=22;x<=70;x++){
        int d=x-peak,h=15;
        if(d<=0)h+=rise*6/(6+d*d);
        else h+=rise-(7+rise)*d/7;
        if(h<8)h=8;
        if(x>22)pulse_ramp(c,x-1,last,x,h);
        last=h;
    }
}
/* FLTR1 uses the stock 1.11 cell and the same graph as LPG and Mod Envelope.
   A..D + H retain the OS's focus, lock and bipolar number formatting. */
static int flt123(void *view,void *c){
    u32 *vt=*(u32 **)view;
    if(page69(view)==13){
        ((Draw69)0x4006ef2a)(view,c);
        if(((Select)vt[188/4])(view,2)==410){
            u8 lock=0;
            int raw=((Get)0x4006538e)(view,410,&lock)&65535;
            int v=raw?raw-16384:0;
            int offset=(v*5+(v<0?-8064:8064))/16128;
            if(offset < -5)offset=-5;
            if(offset > 5)offset=5;
            box73(c,77,34,17,17);
            /* Left and right cutoff knees in the same frequency coordinates. */
            for(int side=0;side<2;side++){
                int knee=85+(side?offset:-offset),y=48-side*7;
                pulse_ramp(c,79,y,knee-1,y);
                pulse_ramp(c,knee-1,y,knee+1,y-4);
                pulse_ramp(c,knee+1,y-4,91,y-4);
            }
        }
        return 1;
    }
    if(page69(view)!=12)return 0;
    int r=((Select)vt[188/4])(view,4);
    if(r!=393&&r!=396&&r!=399)return 0;
    int k=(r-393)/3;
    static const char *const names[]={"MORF","SIZE","RES","FREQ","INT","RES","FREQ","RES","DRV"};
    int adsr[4],v[8]; u8 locks[8]={0};
    void *focus=(u8 *)view+148;
    for(int i=0;i<8;i++){
        int x=24+26*(i&3),y=i<4?27:0;
        int id=i<4?45+i:i==7?49:r+i-4;
        int word=((Get)0x4006538e)(view,id,&locks[i]);
        v[i]=(word>>8)&127;
        int active=locks[i]||(((Select)0x40113558)(focus,i)&255);
        if(i<4||i==7){
            if(i<4)adsr[i]=word;
            int sel=((Select)0x40113346)(focus,i);
            ((Cell)vt[180/4])(view,c,x,y,id,word,sel,locks[i],active,i<4,0);
            continue;
        }
        char b[12];const char *s=names[3*k+i-4];
        if(active&&i==5&&k==1){
            int n=(v[i]*240+63)/127;
            char *p=b;
            if(n>=100)*p++='0'+n/100;
            *p++='0'+n/10%10;*p++='.';*p++='0'+n%10;*p=0;s=b;
        }else if(active){
            int z=v[i]-(!k&&i==5?64:0);
            if(z<0){b[0]='-';number69(b+1,-z);s=b;}
            else s=number69(b,z);
        }
        TEXT69(c,x+9,0,s);
    }
    ((Graph)0x400654ac)(view,c,0,0,0,adsr[0],adsr[1],adsr[2],adsr[3]);
    if(k==2){
        acid134(c,v[4],v[5]);
        ((void(*)(int,int,void*,int,int,int))0x400bbf86u)(0,v[6]<<8,c,76,8,0);
    }else{
        if(!k){
            static const char *const vowel[]={"A","A>E","E","E>I","I","I>O","O","O>U","U"};
            framed100(c,24,0,vowel[(8*v[4]+63)/127]);
        }
        peaks134(c,k,v);
    }
    for(int j=4;j<=6;j++)if(locks[j])
        line69(c,22+26*(j-4),0,23,(!k&&j==4)||(k==2&&j==6)?26:7,1);
    finish69(view,c,2,0);return 1;
}
