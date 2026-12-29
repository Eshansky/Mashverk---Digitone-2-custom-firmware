from pathlib import Path
def install(root):
 def edit(n,*pairs):
  f=root/n
  s=f.read_text()
  for a,b in pairs:
   assert s.count(a)==1,(a,s.count(a))
   s=s.replace(a,b)
  f.write_text(s)
 # 247 and 248 are narrow WaveTone records. Their raw ranges are only
 # extended in the active CYCLE context; never change stock serialization.
 edit('waverider/page.c',('    /* Slot 46 doubles', '''    static u32 limits140[3] __attribute__((section(".data")))= {0};
    for(int i=0;i<3;i++){
        u32 *r=(u32*)RECORD(i==0?247:i==1?248:261);
        if(enable){
            limits140[i]=r[3];
            if(wr_active()==15)r[3]=i?2816:32512;
        }else r[3]=limits140[i];
    }
    /* Slot 46 doubles'''),
 ('if(j==16)cents-=KIT_POINTER && UI_TRACK<16 && KIT_POINTER[52+1163*UI_TRACK+20+2*41]>=64 ? 2400 : 1200;', 'if(j==16&&word>16384)cents=((word-16384)*100+126)/252;'),
 ('else if(kind>=13){\n                    if(!j)', '''else if((kind==14&&j==6)||(dr==3&&j==11)||(dr==2&&j==14))inh119(canvas,cx,y,v[i]);
                else if(kind>=13){
                    if(!j)'''),('                    else if(j==6)inh119(canvas,cx,y,v[i]);',''),('                else if((dr==3&&j==11)||(dr==2&&j==14))inh119(canvas,cx,y,v[i]);',''))
 edit('sampler/fmt.c',('if(smp_func_held&&(j==1||j==9||j==17))return dir>0?25600:0;', '''if(smp_func_held){
                        if(j==1||j==9||j==17)return snap_level(dir)<<8;
                        if(j==16){
                            int n=old-16384;
                            int k=dir>0?(n<0?(n+1)/3072:n/3024+1):(n>0?(n-1)/3024:n/3072-1);
                            return k>5?32512:k< -5?0:16384+k*(k>0?3024:3072);
                        }
                        if(j==5||j==6||j==13||j==14||j==20||j==22)return snap_signed(z,dir)<<8;
                        if(j==2||j==10||j==21||j==23)return snap_dial(z,dir)<<8;
                    }'''),
 ('if(s[SOUND_TYPE]==16 && j>=4&&j<=7)', '''if(s[SOUND_TYPE]==17&&(j==4||j==5))return snap_signed(x,dir)<<8;
                        if(s[SOUND_TYPE]==16&&j>=8&&j<=11){
                            int q=(x*48+63)/127;
                            int k=dir>0?(q/12+1):((q-1)/12);
                            return (k>=4?127:k<=0?0:(k*127+2)/4)<<8;
                        }
                        if(s[SOUND_TYPE]==16 && j>=4&&j<=7)'''),
 
 ('    native_id=0;', '''    native_id=0;
    if(caller==0x400675c4u&&smp_func_held&&delta&&knob>=0&&knob<8){
        int d=delta>0?1:-1;
        if((id>=353&&id<=376)||(id>=377&&id<=392)||(id>=402&&id<=409)||id==410||id==350||id==352||
           id==331||(id>=393&&id<=401)||(id==252||id==256)){
            int bus=0;
            if(id==252||id==256){
                u8 *kit=*(u8 *volatile *)0x800052a0u;
                int tr=*(volatile u8 *)0x42431a6cu;
                bus=kit&&tr<16&&kit[52+1163u*tr+SOUND_TYPE]==19;
            }
            if((id>300||bus)&&id!=389&&id!=365&&id!=366&&id!=383&&id!=404&&id!=405){
                u8 flag=0;int w=((int(*)(void*,u32,u8*))0x4006538eu)((void*)(state-148u),id,&flag);
                if(id==350){
                    int z=(short)w;
                    return (d>0?(z<0?0:16128):(z>0?0:-16128))-z;
                }
                if((unsigned)w<=32512u){
                    int x=w>>8;
                    int n=(id==359||id==378||id==382||id==394||id==410||(bus&&id==252))?snap_signed(x,d):snap_dial(x,d);
                    return (n<<8)-w;
                }
            }
        }
    }'''))
