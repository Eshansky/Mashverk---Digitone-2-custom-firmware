    if(s[SOUND_TYPE]==8 && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_ch __attribute__((section(".data")))=0;
        for(int j=0;j<32;j++)if(id==chids[j]){
            int span=chspan[j],top=chtop[j];
            if(op_event!=last_ch && smp_knob_d && smp_knob_code==(j&7)+1 &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_ch=op_event;
                int dest=chdecode(28,s[SOUND_VALUES+2*chslots[28]]);
                int x=chdecode(j,s[SOUND_VALUES+slot*2]);
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                int pitch=chpitch(j,dest);
                int step=top<127||pitch?1:speed<8?1:2;
                if(smp_func_held && (j==8 || (j>=24&&j<28&&!dest)))
                    return snap_wave(s[SOUND_VALUES+slot*2],7,dir)<<8;
                if(smp_func_held && top==127){
                    if(pitch)return snap_oct(x,64,12,5,dir)<<8;
                    if(j==3||j==7||j==10||j==15)return snap_level(dir)<<8;
                    if(j==14)step=16;
                    else return snap_dial(x,dir)<<8;
                }
                int change=native_turn(id);
                int v=x+(change?change:dir*step);
                if(j>=24&&j<28&&!dest){
                    int q=(x*7+63)/127+(change?change:dir);
                    if(q<0)q=0;
                    if(q>7)q=7;
                    v=(q*127+3)/7;
                }
                if(v<0)v=0;
                if(v>top)v=top;
                return ((v*span+top/2)/top)<<8;
            }
            return value<0?0:value>(span<<8)?span<<8:value;
        }
    }
