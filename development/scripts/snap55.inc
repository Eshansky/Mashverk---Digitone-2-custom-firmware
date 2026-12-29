/* Only invoked after matching a fresh panel event to the current track.
   Search strictly in the direction of travel. Never add a coarse delta
   to an off-grid value. Keep ordinary encoder ranges outside the grid. */
static int snap_oct(int x,int center,int unit,int count,int dir){
    int n=-count*dir;
    for(;;n+=dir){
        int q=center+n*unit;
        if((q-x)*dir>0)return q;
        if(n==count*dir)return x;
    }
}
/* Encoded wavetable selectors can be off-grid after randomization or
   a CHIP macro destination change. Compare the stored byte before decoding. */
static int snap_wave(int x,int last,int dir){
    for(int k=dir>0?0:last;k>=0 && k<=last;k+=dir){
        int q=(k*127+last/2)/last;
        if((q-x)*dir>0)return q;
    }
    return dir>0?127:0;
}
/* Encoded as (x+1)/4. Integral ratios have both low bits set.
   Sub-unity ratios remain accessible with the normal encoder. */
static int snap_ratio(int x,int dir){
    if(dir>0)return x==127?127:(x+1)|3;
    return x<=3?x:((x-4)|3);
}
static int snap_dial(int x,int dir){
    if(dir>0)return x>=96?127:(x/32+1)*32;
    return x?(x-1)/32*32:0;
}
static int snap_signed(int x,int dir){
    return dir>0?(x<1?1:x<64?64:127):(x>64?64:x>1?1:x);
}
static int snap_level(int dir){return dir>0?100:0;}
/* WEST, drums and EP. A negative result delegates to the original
   machine-specific code, including its envelope acceleration. */
static int snap_sc(int t,int j,int x,int dir){
    if(t==10){
        if(j==8)return snap_ratio(x,dir);
        if(j==1||j==10)return snap_wave(x,3,dir);
        if(j==7||j==15)return snap_level(dir);
        if(j==2||j==4||j==9||j==23||j==26||j==31)return snap_signed(x,dir);
        if(j==3||j==5||j==6||(j>=12&&j<=14)||j==24||j==25||j==28)return snap_dial(x,dir);
        return -1;
    }
    if(t==14){
        if(j==1)return dir>0?127:0;
        if(j==7||j==11)return snap_level(dir);
        if(j==14)return snap_signed(x,dir);
        if(j==9||j==12)return snap_dial(x,dir);
        return -1;
    }
    if(j==15)return snap_level(dir);
    if(t==13){
        if(j==8)return snap_signed(x,dir);
        if(j==1||j==6)return -1;
    }else if(j<=4||j==9||(j==12&&t!=12))return -1;
    return snap_dial(x,dir);
}
