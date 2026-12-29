    if((s[SOUND_TYPE]==6||s[SOUND_TYPE]==7) && slot>=25 && slot<=64){
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 used __attribute__((section(".data")))=0;
        int old=*(volatile u16 *)(s+SOUND_VALUES+slot*2);
        int w=s[SOUND_TYPE]==7;
        for(int j=0;j<(w?22:48);j++)if(id==(w?wids[j]:opids[j])){
            int wave=j>=40 && j<44;
            int lo=j<40?oplo[j]:0, span=j<40?opspan[j]:127;
            int top=j<40?optop[j]:(wave?9:127);
            if(w){lo=0;span=j==16?3:127;top=span;}
            int x=j<40?old>>8:old&127;
            if(j>=44)x^=64;
            int v=value<0?0:value>>8;
            if(op_event!=used && smp_knob_d && smp_knob_code==(!w&&j<8?opknobs[j]:(j&7))+1 &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                used=op_event;
                int dir=smp_knob_d>0?1:-1;
                int change=native_turn(id);
                if(change && w && (j==8||j==15)){
                    int next=old+change;
                    return next<0?0:next>32512?32512:next;
                }
                if(change && top==127)v=x+change;
                else if(!w && smp_func_held && j>=8 && j<40 && (j&7)==1 &&
                   2*(s[SOUND_VALUES+2*op_param_slots[j-1]]-oplo[j-1])<opspan[j-1]){
                    v=snap_ratio(x,dir);
                }else if(w && (j==8||j==15)){
                    int q=(old*100+128)>>8;
                    if(smp_func_held)return snap_oct(old,64<<8,12<<8,5,dir);
                    else{
                        int speed=smp_knob_d*dir;
                        int step=speed<4?1:speed<8?5:10;
                        int next=q+dir*step;
                        if((q<6400&&next>6400)||(q>6400&&next<6400))next=6400;
                        q=next;
                    }
                    if(q<0)q=0;
                    if(q>12700)q=12700;
                    return (q*256+50)/100;
                }else if(w && j==0 && smp_func_held){
                    v=dir>0?127:0;
                    for(int i=0;i<8;i++){
                        int q=wsteps[dir>0?i:7-i];
                        if((q-x)*dir>0){v=q;break;}
                    }
                }else if(w && j==6 && smp_func_held){
                    v=dir>0?(x<32?32:x<64?64:x<96?96:127):(x>96?96:x>64?64:x>32?32:0);
                }else if(w && j==12 && smp_func_held){
                    v=dir>0?(x<42?42:x<84?84:127):(x>84?84:x>42?42:0);
                }else if(w && j==9 && smp_func_held){
                    v=dir>0?127:0;
                    for(int i=0;i<8;i++){
                        int q=((dir>0?i:7-i)*127+3)/7;
                        if((q-x)*dir>0){v=q;break;}
                    }
                }else if(w && smp_func_held && j!=16){
                    if(j==3||j==4||j==18||j==19)v=snap_signed(x,dir);
                    else if(j==7||j==10||j==14)v=snap_level(dir);
                    else v=snap_dial(x,dir);
                }else if(!w && smp_func_held && j>=44)v=snap_signed(x,dir);
                else if(!w && smp_func_held && j>=8 && j<40 && (j&7)==3)v=snap_level(dir);
                else if(!w && smp_func_held && (j==4||(j>=8 && j<40 && (j&7)==2))){
                    /* DTUN and FIN have a nonlinear cents display. */
                    int mid=lo+(span+1)/2;
                    v=dir>0?(x<mid?mid:lo+span):(x>mid?mid:lo);
                }else if(!w && smp_func_held && (j==1||j==5)){
                    int q=snap_dial(((x-lo)*127+span/2)/span,dir);
                    v=lo+(q*span+63)/127;
                }else if(wave)v=x+(change?change:dir);
                else if(top<=11){
                    int q=((x-lo)*top+span/2)/span+(change?change:dir);
                    if(q<0)q=0;
                    if(q>top)q=top;
                    v=lo+(q*span+top/2)/top;
                }else{
                    int step=smp_knob_d*dir;
                    /* Fixed frequency and ratio must not skip adjacent values. */
                    int freq=!w && j>=8 && j<40 && (j&7)==1;
                    step=freq||step<8?1:2;
                    v=x+dir*step;
                    int center=w && (j==3||j==4||j==6||j==13||j==14||j==18||j==19);
                    if(!w && (j==4 || (j>=8 && j<40 && (j&7)==2)))center=1;
                    if((j>=44||center) && ((x<64 && v>64)||(x>64 && v<64)))v=64;
                }
            }
            if(w && (j==8||j==15))return value<0?0:value>32512?32512:value;
            if(v<lo)v=lo;
            if(v>lo+span)v=lo+span;
            if(w)return v<<8;
            if(j>=44)v^=64;
            if(j>=40)return (old&0x7f00)|(v>top?top:v);
            for(int i=0;i<8;i++)if(slot==opslots[i])return (v<<8)|(old&127);
            return v<<8;
        }
    }
