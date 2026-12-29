/* Live pattern editor. All addresses are OS 1.11 RAM, never serialized offsets.
   One owner per menu. Editing takes place on YES only. */
typedef struct {u32 mode,pat,track,ctx,steps;int value;u32 error;} Edit139;
Edit139 seq139 PF_DATA={0};
static u32 seed139 PF_DATA=0x812784d1;
static u32 random139(u32 range){
    u32 x=seed139;
    x^=x<<13;x^=x>>17;x^=x<<5;
    seed139=x;return ((x&65535u)*range)>>16;
}
static unsigned get139(const u8 *a){return ((unsigned)a[0]<<8)|a[1];}
static u32 active139(void){return *(volatile u32*)0x42c5a9a0u;}
static u32 track139(void){return *(volatile u8*)0x42431a6cu;}
static u32 length139(u8 *p,unsigned t){
    return get139(p[122201]?p+1701*t+1164:p+122196);
}
static int same139(void){
    return seq139.pat==active139() && seq139.track==track139() &&
      seq139.steps==length139((u8 *)seq139.pat,seq139.track);
}
static u32 context139(u32 pat,u32 t){
    if(t>=16||pat<0x40000400u||pat>0x46800000u-122478)return 0;
    u32 ui=((u32(*)(void))0x4018a97au)();
    if(!ui)return 0;
    u32 ctx=((u32(*)(u32))0x4003efdeu)(ui);
    if(!ctx)return 0;
    u32 tr=((u32(*)(u32))(*(u32*)(*(u32*)ctx+40)))(ctx);
    return tr==pat+t*1701?ctx:0;
}
static int start139(unsigned mode){
    u32 t=track139(),a=active139(),ctx=context139(a,t);
    if(!ctx)return 0;
    u8 *p=(u8 *)a;
    unsigned steps=length139(p,t);
    if(!steps||steps>128)return 0;
    seq139.track=t;seq139.pat=a;seq139.ctx=ctx;seq139.steps=steps;
    seq139.value=mode==1?(signed char)p[t*1701+1156]:0;
    seq139.error=0;seq139.mode=mode;
    return 1;
}
static void swap139(u8 *s,u8 *d){u8 v=*s;*s=*d;*d=v;}
static void pair139(u8 *p,unsigned a,unsigned b){
    swap139(p+2*a,p+2*b);swap139(p+2*a+1,p+2*b+1);
}
static void rekey139(u8 *p,u8 *heads,unsigned step){
    unsigned n=get139(heads+2*step);
    for(unsigned j=0;n<8192&&j<16;j++,n=get139(p+80464+n*2))
        p[27216+6*n+1]=step;
}
static void swapstep139(u8 *p,unsigned t,unsigned a,unsigned b){
    if(a==b)return;
    u8 *tr=p+1701*t,*heads=p+76368+256*t;
    unsigned wa=get139(tr+2*a),wb=get139(tr+2*b);
    /* Suppress these two positions while their notes and parameter lanes move.
       Keep swing on the grid. Don't block audio interrupts. */
    tr[2*a+1]=wa&16;tr[2*b+1]=wb&16;
    for(unsigned k=256;k<1152;k+=128)swap139(tr+k+a,tr+k+b);
    pair139(heads,a,b);
    rekey139(p,heads,a);rekey139(p,heads,b);
    u8 *counts=p+120128+128*t;
    {
        for(u8 *lane=p+97872;lane<p+118512;lane+=258)
            if((lane[1]==t && lane[0]<101)||(lane[1]==(32|t) && lane[0]>=80 && lane[0]<=90 && lane[0]!=82))pair139(lane+2,a,b);
        swap139(counts+a,counts+b);
    }
    tr[2*a]=wb>>8;tr[2*b]=wa>>8;
    __asm__ volatile("" ::: "memory");
    tr[2*a+1]=(wb&~16u)|(wa&16);
    tr[2*b+1]=(wa&~16u)|(wb&16);
}
static int pitch139(int base,int shift,int scale,int root){
    int n=base+shift;
    if(n<0)n+=12;
    if(n>127)n-=12;
    if(scale>=35)return n;
    const u8 *degrees=(const u8 *)0x4020ec20u+13*scale;
    for(int i=0;i<12;i++){
        int v=n+(shift>0?i:-i);
        if(v<0)v+=12;
        if(v>127)v-=12;
        if(degrees[(v+12-root)%12])return v;
    }
    return base;
}
static unsigned transform139(void){
    u8 *p=(u8*)seq139.pat;
    unsigned t=seq139.track,len=seq139.steps,op=seq139.value,count=0,trigs=0;
    u8 *tr=p+1701*t,*heads=p+76368+t*256,*hdr=p+122176;
    if(op>8||!len||len>128)return 2;
    /* Verify all lists before writing any step. No pool allocation, no
       reordering within a chord and no writes to another track. */
    for(unsigned i=0;i<len;i++){
        unsigned n=get139(heads+2*i);
        if(tr[2*i+1]&1){trigs++;if(n!=65535)count++;}
        for(unsigned k=0;n!=65535;k++){
            if(n>=8192||k>=16)return 2;
            u8 *r=p+27216+6*n;
            if(r[0]!=t||r[1]!=i)return 2;
            n=get139(p+80464+2*n);
        }
    }
    u32 state=seed139^PERF_NOW;seed139=state?state:1;
    if(!same139())return 2;
    if(op<2){
        if(!trigs){
            if(op)return 1;
            /* Seed a genuinely empty grid at 1/4 density. Use the OS note
               allocator. Never repurpose muted notes or inactive locks. */
            for(unsigned i=0;i<len;i++)
                if(get139(heads+2*i)!=65535 || p[120128+128*t+i])return 1;
            unsigned left=(len+3)>>2;
            for(unsigned i=0;i<len && left;i++){
                if(random139(len-i)>=left)continue;
                if(!same139())return 2;
                ((void(*)(u32,u32,int,int))0x40054690u)(seq139.ctx,i,1,1);
                if(!(tr[2*i+1]&1))return 2;
                left--;
            }
            return 0;
        }
        if(!op){
            for(unsigned i=len-1;i;i--)swapstep139(p,t,i,random139(i+1));
        }else{
            for(unsigned i=0;i<len/2;i++)swapstep139(p,t,i,len-1-i);
        }
        return 0;
    }
    if(!count)return 1;
    unsigned scale=(hdr[33]&4)?tr[1170]:hdr[29];
    unsigned root=(hdr[33]&2)?tr[1172]:hdr[31];
    if(root>11)root=0;
    unsigned slot=0;
    for(unsigned i=0;i<len;i++){
        unsigned n=get139(heads+2*i);
        if(!(tr[2*i+1]&1)||n==65535)continue;
        int val=0;
        if(op==2){val=(int)random139(24)-12;if(val>=0)val++;}
        else if(op==3)val=2+random139(77);
        else if(op==4)val=(int)random139(47)-23;
        else if(op==5)val=1+random139(127);
        else if(op==8)val=255;
        else if(count==1)val=op==6?127:1;
        else val=1+(126*(op==6?slot:count-1-slot)+(count-1)/2)/(count-1);
        slot++;
        for(unsigned k=0;n<8192&&k<16;k++){
            u8 *r=p+27216+6*n;
            if(op==2)r[2]=pitch139(r[2]<128?r[2]:(tr[1157]&127),val,scale,root);
            else r[op==3?4:op==4?5:3]=(u8)val;
            n=get139(p+80464+2*n);
        }
    }
    return 0;
}
static void delta139(int d){
    int n=seq139.value+d,lo=seq139.mode==1?-36:0,hi=seq139.mode==1?36:8;
    seq139.value=n<lo?lo:n>hi?hi:n;
    seq139.error=0;smp_overlay_dirty=1;
}
static int key139(u32 key,int func){
    if(seq139.mode&&!same139()){seq139.mode=0;smp_overlay_dirty=1;return 1;}
    if(!seq139.mode){
        if(!func||(key!=52&&key!=54)||destination138)return 0;
        int (*held)(int)=(void*)0x4011f7e4u;
        if(held(16)||held(18)||held(23))return 0;
        start139(key==52?1:2);
    }else if(key==12)seq139.mode=0;
    else if(key==10){
        if(context139(seq139.pat,seq139.track)!=seq139.ctx)seq139.mode=0;
        else{
            unsigned err=seq139.mode==1?0:transform139();
            if(err){seq139.error=err;smp_overlay_dirty=1;return 1;}
            int amount=seq139.mode==1?seq139.value:
                (signed char)((u8*)seq139.pat)[1701*seq139.track+1156];
            /* Native setter notifies the active pattern view. */
            ((void(*)(u32,int))0x40050a4e)(seq139.ctx,amount);
            seq139.mode=0;
        }
    }else if(key==11||key==14)delta139((key==11?1:-1)*(seq139.mode==1?1:-1));
    else if(key==13||key==15)delta139((key==15?1:-1)*(seq139.mode==1?12:4));
    else if(key==52||key==54)delta139((key==52?1:-1)*(seq139.mode==1?1:-1));
    else if(key==49||(key>=41&&key<=48)){if(seq139.mode==1)delta139(-seq139.value);}
    else{seq139.mode=0;smp_overlay_dirty=1;return 0;}
    smp_overlay_dirty=1;return 1;
}
