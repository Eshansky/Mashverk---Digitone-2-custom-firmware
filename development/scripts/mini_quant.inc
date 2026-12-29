    if(s[SOUND_TYPE]==11 && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_mi __attribute__((section(".data")))=0;
        for(int j=0;j<16;j++)if(id==miids[j]){
            if(op_event!=last_mi && smp_knob_d && smp_knob_code==(j&7)+1 &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_mi=op_event;
                int old=(s[SOUND_VALUES+slot*2]<<8)|s[SOUND_VALUES+slot*2+1];
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                if(j<12 && !(j&3)){
                    int q=andecode(0,old),n=q+dir*(smp_func_held?1200:speed<4?1:speed<8?5:10);
                    if(!smp_func_held&&q*n<0)n=0;
                    if(n< -6400)n=-6400;
                    if(n>6300)n=6300;
                    return ((n+6400)*256+50)/100;
                }
                int x=old>>8;
                if(j<12&&(j&3)==1)x=(((x*3+63)/127+dir)*127+1)/3;
                else x+=dir*(smp_func_held?16:speed<8?1:2);
                return x<0?0:x>127?32512:x<<8;
            }
            return value<0?0:value>32512?32512:value;
        }
    }
