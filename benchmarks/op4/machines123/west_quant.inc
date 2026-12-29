    if((s[SOUND_TYPE]==10||s[SOUND_TYPE]==5||s[SOUND_TYPE]==11||s[SOUND_TYPE]==12||s[SOUND_TYPE]==13||s[SOUND_TYPE]==14||s[SOUND_TYPE]==15) && slot>=25 && slot<=64){
        /* Sample steps already include the correct direction and lock value.
           MIDI, program recall and kit writes use the original signed codes. */
        if(s[SOUND_TYPE]==15&&(id==drids[1]||id==drids[5]||id==drids[10]||id==drids[11]))return value<0?0:value>32512?32512:value;
        extern int smp_knob_code;
        extern u32 op_event;
        static u32 last_sc __attribute__((section(".data")))=0;
        for(int j=0;j<(s[SOUND_TYPE]==10?32:s[SOUND_TYPE]==15?12:16);j++)if(id==(s[SOUND_TYPE]==10?scids:drids)[j]){
            if(op_event!=last_sc && smp_knob_d && smp_knob_code==(s[SOUND_TYPE]==15?(j==2?4:j==6?8:j==8?1:j==9?7:j+1):(j&7)+1) &&
               *(volatile u32 *)0x4058E8D4u-smp_knob_at<=30u &&
               s==(*(u8 *volatile *)0x800052a0u)+52+1163u*(*(volatile u8 *)0x42431a6cu)){
                last_sc=op_event;
                int old=(s[SOUND_VALUES+slot*2]<<8)|s[SOUND_VALUES+slot*2+1];
                int dir=smp_knob_d>0?1:-1,speed=dir*smp_knob_d;
                int twin=s[SOUND_TYPE]==15;
                if(twin && j!=0 && j!=4){
                    int x=(old>>8)&127;
                    if(j==7)return dir>0?32512:0;
                    if(smp_func_held && (j==2||j==6))return (dir>0?(x<64?64:127):(x>64?64:0))<<8;
                    int step=native_turn(id);
                    x+=step?step:dir;
                    return x<0?0:x>127?32512:x<<8;
                }
                if(smp_func_held){
                    if(!j||twin)return snap_oct(old,64<<8,12<<8,5,dir);
                    int snapped=snap_sc(s[SOUND_TYPE],j,old>>8,dir);
                    if(snapped>=0)return snapped<<8;
                }
                int change=native_turn(id);
                if(!j||twin){
                    if(change){
                        int next=old+change;
                        return next<0?0:next>32512?32512:next;
                    }
                    int q=((old*100+128)>>8)-6400,n=q+dir*(speed<4?1:speed<8?5:10);
                    if(!smp_func_held&&q*n<0)n=0;
                    if(n< -6400)n=-6400;
                    if(n>6300)n=6300;
                    return ((n+6400)*256+50)/100;
                }
                int x=old>>8;
                if(s[SOUND_TYPE]==14 && j==2 && smp_func_held){
                    static const int oct[]={0,21,42,64,85,106,127};
                    int k=dir>0?0:6;
                    while(k+dir>=0 && k+dir<=6 && (oct[k]-x)*dir<=0)k+=dir;
                    return oct[k]<<8;
                }
                if(change)dir=change;
                if(s[SOUND_TYPE]==13 && j==1)return dir>0?32512:0;
                else if(s[SOUND_TYPE]==10 && (j==22||j==30)){
                    int k=(x<117?(x*11+63)/127:10+(x-114)/3)+dir;
                    if(k<0)k=0;
                    if(k>14)k=14;
                    x=k<=10?(k*127+5)/11:115+3*(k-10);
                }else if((s[SOUND_TYPE]==10?sctop[j]:(s[SOUND_TYPE]==14?j==8:j==1)?3:127)<127){
                    int span=s[SOUND_TYPE]==10?scspan[j]:127,top=(s[SOUND_TYPE]==10?sctop[j]:(s[SOUND_TYPE]==14?j==8:j==1)?3:127),k=(x*top+span/2)/span+dir;
                    if(k<0)k=0;
                    if(s[SOUND_TYPE]==5 && j==1){
                        if(x<22 && dir>0)k=1+dir;
                        if(k<1)k=1;
                    }
                    if(k>top)k=top;
                    x=(k*span+top/2)/top;
                }
                else {
                    if(change){x+=change;return x<0?0:x>127?32512:x<<8;}
                    int oldx=x;
                    int ratio=s[SOUND_TYPE]==10 && j==8;
                    int bipolar=(s[SOUND_TYPE]==14&&(j==6||j==14))||(s[SOUND_TYPE]==13&&j==8)||(s[SOUND_TYPE]==10 && (j==2||j==4||j==9||j==18||j==23||j==26||j==31));
                    x+=dir*(smp_func_held?16:(ratio||speed<8)?1:2);
                    if(!smp_func_held && bipolar && (oldx-64)*(x-64)<0)x=64;
                }
                return x<0?0:x>127?32512:x<<8;
            }
            return value<0?0:value>32512?32512:value;
        }
    }
