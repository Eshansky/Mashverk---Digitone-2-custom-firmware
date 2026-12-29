    if(s[SOUND_TYPE]==9 && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_cz __attribute__((section(".data")))=0;
        for(int j=0;j<40;j++)if(id==czids[j]){
            int lo=czlo[j],span=czspan[j],top=cztop[j];
            if(op_event!=last_cz && smp_knob_d && smp_knob_code==(j&7)+1 &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_cz=op_event;
                int x=czdecode(j,s[SOUND_VALUES+slot*2]);
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                int step=top<99?1:speed<8?1:2;
                if(smp_func_held&&top>=99)step=10;
                int change=native_turn(id);
                int v=x+(change?change:dir*step);
                if(smp_func_held){
                    if(j<2)return snap_wave(s[SOUND_VALUES+slot*2],32,dir)<<8;
                    if(j==4)v=snap_oct(x,24,12,2,dir);
                    if(j==5)v=snap_oct(x,36,12,3,dir);
                    if(j==6)v=dir>0?(x<60?60:120):(x>60?60:0);
                    if(j==7||j==8||j==9)v=snap_dial(x,dir);
                    if(j==10||j==11)v=snap_level(dir);
                }
                if(!change && j==6 && (x-60)*(v-60)<0)v=60;
                if(v<0)v=0;
                if(v>top)v=top;
                return (lo+(v*span+top/2)/top)<<8;
            }
            return value<(lo<<8)?lo<<8:value>((lo+span)<<8)?(lo+span)<<8:value;
        }
    }
