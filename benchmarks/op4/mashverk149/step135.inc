    if(caller==0x400675c4u && id==328 && knob==5 && delta){
        u8 flag=0;
        int word=((int(*)(void *,u32,u8 *))0x4006538eu)((void *)(state-148u),id,&flag);
        if((unsigned)word>4096u)return 0;
        int n=(word>>8)+(delta>0?1:-1);
        return ((n<0?0:n>16?16:n)<<8)-word;
    }
    if(caller==0x400675c4u && delta && (id==257||id==230||id==261||id==248)){
        u8 *kit=*(u8 *volatile *)0x800052a0u;
        int track=*(volatile u8 *)0x42431a6cu;
        if(kit&&track<16){
            int t=kit[52+1163u*track+SOUND_TYPE];
            int speed=t==18&&knob==4&&(id==257||id==230);
            int anim=t==18&&knob==7&&(id==261||id==248);
            if(speed||anim){
                u8 flag=0;
                int (*get)(void *,u32,u8 *)=(void *)0x4006538eu;
                int word=get((void *)(state-148u),id,&flag);
                if((unsigned)word>32767u)return 0;
                int z=word>>8,d=delta>0?1:-1;
                if(anim){
                    int n=z+d;
                    return ((n<0?0:n>11?11:n)<<8)-word;
                }
                if(speed){
                    int mode=get((void *)(state-148u),id==257?261:248,&flag);
                    if(mode<1280){
                        if(smp_func_held)return ((d>0?(z>64?64:0):(z<64?64:127))<<8)-word;
                        u32 dial=*(volatile u32 *)(0x4243325cu+68u*DIAL+16);
                        return ((int (*)(u32,int,int,u32,int))0x4011336eu)(state,knob,-delta,dial,fine);
                    }
                    d=-d;
                }
                int h=(z>>3)+d;
                return (h<0?0:h>15?32512:((h*127+7)/15)<<8)-word;
            }
        }
    }
