/* Peak detector uses the last complete telemetry frame. Time is in
 * 32-sample control blocks at 48 kHz. Q15 attack and release smoothing. */
static void follower136(unsigned i,Voice *x,const u16 *v,unsigned src,int trig){
    if(input136[i]!=src){x->y=0;x->step=0;input136[i]=src;}
    if(v[5]&&trig){x->y=0;x->step=0;}
    int gain=(v[2]>>8)&127;
    int y=age136>=32?0:(peaks136[src-1]*(gain+1))>>6;
    if(y>32767)y=32767;
    int d=y-x->y;
    if(d>=0)x->step=((v[1]>>8)&127)*3;
    else if(x->step>0){--x->step;return;}
    unsigned j=(v[d>=0?0:4]>>8)&127;
    unsigned k=coeff136[j];
    if(d>0)x->y+=(d*k+32767)>>15;
    if(d<0)x->y-=((-d)*k+32767)>>15;
}
