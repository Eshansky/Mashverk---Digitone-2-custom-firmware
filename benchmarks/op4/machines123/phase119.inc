/* One focus and bandwidth marker per all-pass cascade. The horizontal
   coordinate follows the frequency encoder's logarithmic scale. */
static void phase119(void *c,int y,int freq,int width){
    int cursor=4+(freq*36+63)/127;
    int span=2+(width*14+63)/127;
    int last=0;
    for(int i=0;i<=44;i++){
        int d=i-cursor;
        int h=(12*span*span)/(span*span+d*d);
        if(i)pulse_ramp(c,23+i,y+9+last,24+i,y+9+h);
        if(i%4==2)line69(c,24+i,y+7,1,1,0);
        last=h;
    }
    for(int i=0;i<3;i++)line69(c,23+cursor+i,y+21,1,1,0);
    line69(c,24+cursor,y+22,1,2,0);
    for(int j=0;j<2;j++){
        int k=cursor+(j?span:-span);
        if(k>0&&k<44)line69(c,24+k,y+12,1,3,0);
    }
}
static void stages119(void *c,int x,int y,int n){
    for(int i=0;i<4;i++){
        int a=n*4-127*i,h=6+3*i;
        int z=x-1+6*i;
        box73(c,z,y+8,5,h);
        if(a>0)line69(c,z+2,y+10,1,a>=127?h-4:1+(h-5)*a/127,0);
    }
}
static void blend119(void *c,int x,int y,int n){
    int p=x+(18*n+63)/127;
    pulse_ramp(c,x,y+20,x+18,y+10);
    pulse_ramp(c,x,y+10,x+18,y+20);
    for(int i=0;i<3;i++){
        line69(c,p-i,y+9-i,2*i+1,1,0);
        line69(c,p-i,y+21+i,2*i+1,1,0);
    }
}
