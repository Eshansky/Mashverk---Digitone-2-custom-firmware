/* 128x64. Origin is at the lower left. All SYN glyphs live inside the
   23x17 area above their caption, except for the shared XY and focus plots. */
static void vxy119(void *c,int a,int b){
    int x=57+(30*a+63)/127,y=48-(10*b+63)/127;
    label25(c,49,46,"A");label25(c,95,46,"B");
    label25(c,49,35,"C");label25(c,95,35,"D");
    op_line(c,55,35,89,35);op_line(c,55,51,89,51);
    op_line(c,54,36,54,50);op_line(c,90,36,90,50);
    for(int z=56;z<90;z+=2)if(w_abs(z-x)>2)px(c,z,y);
    for(int z=37;z<=49;z+=2)if(w_abs(z-y)>2)px(c,x,z);
    for(int z=-1;z<=1;z++)column(c,x+z,y-1,y+1);
    px(c,72,50);px(c,72,36);px(c,55,43);px(c,89,43);
}
static void wave119(void *c,int x,int y,int n){
    /* One cycle from the first bank used by the oscillators, at 21 points. */
    static const signed char w[4][21]=BANK119;
    int k=n<42?0:n<84?1:2,t=n-42*k,d=42+(k==2),last=0;
    for(int i=0;i<=20;i++){
        int z=w[k][i]*(d-t)+w[k+1][i]*t;
        int h=(z+(z<0?-d*8:d*8))/(d*16);
        if(i)op_line(c,x+i-11,y+last,x+i-10,y+h);
        last=h;
    }
}
static void interval119(void *c,int x,int n,const char *text){
    int d=(48*n+63)/127-24;
    label25(c,x,44,text);
    for(int t=-2;t<=2;t++)column(c,x+5*t,35,35+(t==0?3:1));
    int z=x+(10*d+(d<0?-12:12))/24;
    op_line(c,x,37,z,37);column(c,z,36,39);
    op_line(c,z-1,39,z+1,39);
}
/* The upper line is the DSP's triangular attenuation window. The eight
   stems show the programmed partial levels through that window, including
   odd/even balance and tilt. No audio or filter state is read. */
static void spec119(void *c,void *view,const int *v,int cpu){
    int step=cpu?6:9,base=cpu?51:53;
    int inv=127-v[2],slope=120+1400*inv*inv/16129;
    int center=7*v[1],pos=base+(center*step+63)/127;
    op_line(c,pos-2,51,pos+2,51);op_line(c,pos-1,50,pos+1,50);px(c,pos,49);
    int last=0;
    for(int t=0;t<=step*7;t++){
        int m=w_abs(127*t-center*step)*slope/step;
        if(m>127000)m=127000;
        int gain=127-(m*v[3]+63500)/127000;
        int high=36+(gain*11+63)/127;
        if(t)op_line(c,base+t-1,last,base+t,high);
        last=high;
        if(t%step==0){
            int i=t/step,x=base+t;
            u8 flag=0;
            int h=(GET_VALUE(view,drids[8+i],&flag)>>8)&127;
            int balance=(i&1)?128-v[4]:v[4];
            if(balance>64)balance=64;
            h=(h*balance+32)/64;
            h=(h*(512+(2*i-7)*(v[5]-64))+256)/512;
            if(h>127)h=127;
            int height=(h*gain*9+8064)/16129;
            if(h&&gain>16&&!height)height=1;
            if(height>high-36)height=high-36;
            if(height)for(int d=-1;d<=1;d++)column(c,x+d,35,34+height);
            else px(c,x,35);
        }
    }
}
/* Same layer cutoff curve on OP-4 and TWIN, relative to the encoder row. */
static void layer_filter121(void *c,int cx,int y,int value){
    int d=w_abs(value-64),dir=value<64?1:-1,k=cx+dir*(7-d*14/64);
    op_line(c,cx-8*dir,y+20,k,y+20);
    op_line(c,k,y+20,cx+8*dir,y+(d?10:20));
}
static void inh119(void *c,int x,int y,int v){
    for(int k=0;k<6;k++){
        int z=x-9+2*k+(k*k*k*v+960)/1920;
        column(c,z,y+9,y+21-k);
    }
    op_line(c,x-10,y+8,x+10,y+8);
}
static void partial119(void *c,int x,int y,int n){
    /* Slider with thirteen positions. Leave one pixel of air around the cap. */
    int p=y+9+(n?1+((n-1)*11+63)/126:0);
    for(int i=0;i<5;i++){
        int a=i&1?6:5;
        op_line(c,x-8,y+7+4*i,x-a,y+7+4*i);
        op_line(c,x+a,y+7+4*i,x+8,y+7+4*i);
    }
    column(c,x,y+7,p-2);column(c,x,p+2,y+23);
    op_line(c,x-3,p-1,x+3,p-1);op_line(c,x-3,p+1,x+3,p+1);
    if(n)op_line(c,x-4,p,x+4,p);
    else{px(c,x-4,p);px(c,x+4,p);}
}
