static void rail134(void *c,int l,int r){
    for(int i=l+1;i<r;i++){cydot134(c,i,42);cydot134(c,i,50);}
    cycol134(c,l,43,49);cycol134(c,r,43,49);
}
static void top134(void *c,int i,int x,const char *s,int n,int active,int fine){
    if(i==0){
        if(active){label25(c,x,44,s);return;}
        rail134(c,x-10,x+10);
        int a=((fine+128)>>8)-64;
        char t[5];int k=0;
        if(a<0){t[k++]='-';a=-a;}
        if(a>=10)t[k++]='0'+a/10;
        t[k++]='0'+a%10;t[k]=0;
        label25(c,x,44,t);
        for(int j=k-1;j<3;j++){
            cydot134(c,x-4-2*j,44);cydot134(c,x+4+2*j,44);
        }
    }else if(i==1){
        label25(c,x,46,s);
        int w=(n*16+63)/127;
        for(int k=-8;k<8;k++){cydot134(c,x+k,42);if(k+8<w)cydot134(c,x+k,43);}
        cydot134(c,x-9,43);cydot134(c,x+8,43);
    }else if(i==2){
        label25(c,x,46,s);
        cycol134(c,x-9,43,49);cycol134(c,x+9,43,49);
        int mark=(16*n+63)/127-8;
        for(int j=-8;j<=8;j+=2)cydot134(c,x+j,42);
        for(int j=-1;j<=1;j++)cycol134(c,x+mark+j,42,44);
    }else{
        rail134(c,x-10,x+10);
        /* Inverse W, then the one-based index in the native typeface. */
        for(int a=-9;a<=-3;a++){
            int k=a+9;
            int mask=k==0||k==6?127:k==1||k==5?67:k==3?115:125;
            for(int z=0;z<7;z++)if(mask&(1<<z))cydot134(c,x+a,43+z);
        }
        if(n<99)label25(c,x+4,44,s);
        else{
            /* Stock numeric face is 14 px for 128. Use the existing 3x5 face
               and leave one clean pixel on both sides of the number. */
            static const unsigned short num[]={0x7b6f,0x2c97,0x73e7,0x73cf,0x5bc9,0x79cf,0x79ef,0x7252,0x7bef,0x7bcf};
            cycol134(c,x-1,44,48);
            for(int j=1;j<3;j++){
                unsigned bits=num[(unsigned)(s[j]-'0')%10];
                for(int z=0;z<15;z++)if(bits&(1u<<(14-z)))cydot134(c,x-2+4*j+z%3,48-z/3);
            }
        }
    }
}
static void depth134(void *c,int x,int v,int speed,int sync){
    if(speed)v=127-v;
    int end=speed?((sync?((v>>3)*18+7)/15:(v*18+63)/127)-9):
                  (v>=64?(v-61)/7:-(9*(64-v)+32)/64);
    for(int i=-9;i<=9;i++){
        if(speed){
            if(i==-9||i==9)cycol134(c,x+i,7,8);
            else if((i&1)==0)cydot134(c,x+i,7);
        }else if((i>=0&&i<=end)||(i<=0&&i>=end))cycol134(c,x+i,7,9);
        else if((i&1)==0)cydot134(c,x+i,8);
    }
    if(speed){cycol134(c,x+end,7,10);cydot134(c,x+end-1,9);cydot134(c,x+end+1,9);}
}
