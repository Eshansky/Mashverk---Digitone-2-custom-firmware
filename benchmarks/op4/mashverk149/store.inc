/* 0xD6 is reserved for HW69. A speed nibble of 13 was never valid.
   Preserve MOD (incl. reset and 15 bit depth). Old readers see PG depth 0. */
static inline const u16 *ins_pack(u16 *out,const u16 *v,u8 *s){
    unsigned m=machine100(v[13]);
    if(m==5)return v;
    if(m>=6)m+=2;else if(m==4)m=7;
    if(m==2)m=6; /* Tape with BIAS, independent of old hiss level. */
    else if(m==3)m=5; /* Preserve the HW102 Reverse ID in kits. */
    if(m>=2){
        unsigned pack=0,sum=0x93+m+(v[5]?17:0);
        for(unsigned j=0;j<4;j++){
            unsigned a=knob100(v,j*2),b=knob100(v,j*2+1);
            pack|=(b>>1)<<(j*6);
            out[j]=(v[j]&0x7f00)|a|((b&1)<<7);
            sum+=(2*j+1)*a+(2*j+3)*b;
        }
        s[28]=pack;s[29]=pack>>8;s[354]=pack>>16;
        out[4]=(v[4]&0x7f00)|0xfc;
        out[5]=(v[5]?0x8000:0)|0x6000|((sum&255)<<4)|m;
        out[6]=0xd600;out[7]=v[7];return out;
    }
    if(!(v[13]&0x8000))return pulse_pack(out,v,s);
    for(u32 k=0;k<4;k++)out[k]=(v[k]&0x7f00)|0xff;
    out[4]=(v[4]&0x7f00)|0xfd;
    out[5]=(v[5]?0x8000:0)|(v[13]&32767);
    out[6]=0xd600;out[7]=v[7];
    s[28]=0x46;s[29]=0x53;s[354]=0xb7^(out[5]>>8)^out[5];
    return out;
}
static inline void ins_unpack(u16 *v,const u8 *s){
    if(v[6]==0xd600 && (v[4]&255)==0xfc && (v[5]&0x7000)==0x6000){
        unsigned m=v[5]&15,sum=0x93+m+((v[5]>>15)*17);
        unsigned pack=s[28]|((unsigned)s[29]<<8)|((unsigned)s[354]<<16);
        unsigned check=(v[5]>>4)&255;
        for(unsigned j=8;j<20;j++)v[j]=ext_default[j];
        for(unsigned j=0;j<4;j++){
            unsigned a=v[j]&127,b=((v[j]>>7)&1)|(((pack>>(j*6))&63)<<1);
            v[lane100(2*j)]|=a;
            v[lane100(2*j+1)]|=b;
            sum+=(2*j+1)*a+(2*j+3)*b;
        }
        for(unsigned j=0;j<5;j++)v[j]&=0x7f00;
        v[5]=(v[5]>>15)<<8;v[6]=0x2300;
        if((m==2 || m==5 || m==6 || m==7 || m==8 || m==9 || m==10) && check==(sum&255)){
            if(m==2)v[lane100(6)]=(v[lane100(6)]&0xff00)|64;
            v[13]=(v[13]&127)|tag100(m>=8?m-2:m==7?4:m==5?3:2);
            return;
        }
        /* Unsupported HW102 effects and invalid data start with the gate off. */
        for(unsigned j=8;j<20;j++)v[j]=ext_default[j];
        return;
    }
    if(v[6]!=0xd600 || (v[4]&255)!=0xfd || s[28]!=0x46 || s[29]!=0x53 ||
       (v[5]&127)==127 || (u8)(0xb7^(v[5]>>8)^v[5])!=s[354]){
        pulse_unpack(v,s);return;
    }
    u16 cfg=v[5]|0x8000;
    for(u32 i=0;i<5;i++)v[i]&=0x7f00;
    v[5]=(v[5]>>15)<<8;v[6]=0x2300;
    for(u32 i=8;i<20;i++)v[i]=ext_default[i];
    v[13]=cfg;
}
