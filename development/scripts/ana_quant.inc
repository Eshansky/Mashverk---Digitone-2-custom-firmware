    if(s[SOUND_TYPE]==10 && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_an __attribute__((section(".data")))=0;
        for(int j=0;j<22;j++)if(id==anids[j]){
            int span=anspan[j],top=antop[j];
            if(op_event!=last_an && smp_knob_d && smp_knob_code==(j<7?j+1:j<15?j-6:j-14) &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_an=op_event;
                int old=(s[SOUND_VALUES+slot*2]<<8)|s[SOUND_VALUES+slot*2+1];
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                if(!j){
                    int q=andecode(0,old);
                    int next=q+dir*(smp_func_held?1200:speed<4?1:speed<8?5:10);
                    if(!smp_func_held && q*next<0)next=0;
                    if(next< -6400)next=-6400;
                    if(next>6300)next=6300;
                    return ((next+6400)*256+50)/100;
                }
                int x=andecode(j,old);
                int step=top<100?1:smp_func_held?16:speed<8?1:2;
                int v=x+dir*step;
                if(v<0)v=0;
                if(v>top)v=top;
                return ((v*span+top/2)/top)<<8;
            }
            return value<0?0:value>(span<<8)?span<<8:value;
        }
    }
