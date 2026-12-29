#include "eq70.h"
/* dB in units of 1/64. x >= 257. No floating point on the UI processor. */
static int loggain(u32 x){
    int d=0;
    while(x>=256){x>>=1;d+=193;}
    return d+decibels[x-128];
}
static int eq_y(int x,const int *v){
    int y=0;
    for(int j=0;j<3;j++){
        int gain=v[j];
        if(gain==64)continue;
        int d=ex[x]-ew[v[4+j]];
        u32 z;
        if(!j){
            if(d>256)continue;
            z=d< -256?0:shelf[d+256];
        }else{
            if(d<0)d= -d;
            if(d>=320)continue;
            z=(bell[d]*eqsq[v[j==1?7:3]])>>7;
        }
        y+=loggain(z+eg[gain])-loggain(z+ei[gain]);
    }
    y=26+((y*5+128)>>8);
    return y<10?10:y>43?43:y;
}
void eq69_draw(void *view,void *c){
    u32 *vt=*(u32 **)view;
    if(page69(view)!=12||((Select)vt[188/4])(view,0)!=341){
        ((Draw69)0x4006ef2a)(view,c);return;
    }
    static const char *const lab[]={"GAIN1","GAIN2","GAIN3","Q3","FRQ1","FRQ2","FRQ3","Q2"};
    int v[8];
    for(int i=0;i<8;i++){
        int x=33+26*(i&3),y=i<4?46:0;
        u8 lock=0;
        v[i]=(((Get)0x4006538e)(view,341+i,&lock)>>8)&127;
        int show=((Select)0x40113558)((u8 *)view+148,i)&255;
        const char *s=i<3?eqdb[v[i]]:(i==3||i==7)?eqq[v[i]]:eqhz[v[i]];
        TEXT69(c,x,y,show?s:lab[i]);
        if(lock)line69(c,x-12,y,25,7,1);
    }
    /* Leave the track HUD and page dots intact. */
    int prev=eq_y(0,v);
    for(int k=0;k<=96;k++){
        if(!(k&1))line69(c,24+k,26,1,1,0);
        int y=eq_y(k,v),a=y<prev?y:prev,b=y>prev?y:prev;
        if(a==b)line69(c,24+k,a,1,1,0);
        else line69(c,24+k,a+(y>prev),1,b-a,0);
        prev=y;
    }
    for(int i=0;i<3;i++){
        int k=(v[4+i]*96+63)/127,y=eq_y(k,v),x=k+24;
        u32 *canvas=c;
        if(canvas[4] && canvas[1]==128 && canvas[2]>=48 && canvas[3]>=2){
            for(int col=x-1;col<=x+1;col++)for(int row=y-1;row<=y+1;row++)
                ((u32 *)canvas[4])[col*canvas[3]+(row>>5)]&=~(0x80000000u>>(row&31));
        }
        line69(c,x-1,y-2,3,1,0);line69(c,x-1,y+2,3,1,0);
        line69(c,x-2,y-1,1,3,0);line69(c,x+2,y-1,1,3,0);
    }
    finish69(view,c,2,0);
}
