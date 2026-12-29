/* Live lane. MOD 0..7, Pulse 8..15, one nibble per step at 16..19.
   Bit 3 is enabled. The other three bits remember level even while muted. */
extern u32 pulse_cursor;
static inline u32 pulse_len(u32 sound){
    u32 n=ext_get(sound,9)>>8;
    return n && n<=16 ? n:16;
}
static inline u32 pulse_index(u32 sound){
    u32 n=pulse_len(sound);
    return pulse_cursor<n ? pulse_cursor:n-1;
}
static inline u32 pulse_step(u32 sound,u32 k){
    return (ext_get(sound,16+(k>>2))>>((k&3)*4))&15;
}
static inline u16 pulse_read(u32 sound,u32 slot){
    if(slot==114)return (1+(pulse_step(sound,pulse_index(sound))&7))<<8;
    return ext_get(sound,slot-101);
}
static inline int pulse_change(u32 sound,u32 step,u32 nibble){
    u32 col=16+(step>>2),shift=(step&3)*4;
    u16 old=ext_get(sound,col);
    u16 next=(old & ~(15u<<shift))|((nibble&15)<<shift);
    if(old==next)return 0;
    ext_set(sound,col,next);
    return 1;
}
static inline void pulse_set(u32 sound,u32 value){
    u32 k=pulse_index(sound),v=value>>8;
    if(v<1)v=1;
    if(v>8)v=8;
    pulse_change(sound,k,(pulse_step(sound,k)&8)|(v-1));
}
/* The stock audio sound writer already finished the id map at this point.
   Stored id 0 is not a parameter: ids 0,4,...,32 all load into sink 0 in
   sequence. The last write wins. +354 is the padding after the 16 ARP
   offsets, before the end marker at +355. Neither is used for a stock or
   MOD-only save. Do not touch the scale and mute masks (+242 and +336).
   Format has 8x16+24 bits. Keep all 15 depth bits, 7-bit knob positions
   and a format bit. Escape 0xd6 so the HW69 tag remains unambiguous. */
static inline const u16 *pulse_pack(u16 *out,const u16 *v,u8 *s){
    u32 i;
    for(i=8;i<20 && v[i]==ext_default[i];i++){}
    if(i==20)return v;
    for(i=0;i<4;i++)out[i]=v[16+i];
    u32 dest=(v[3]>>8)&127;
    u32 flags=((v[8]>>8)&7)|((((v[9]>>8)-1)&15)<<3)|(v[14]?128:0);
    out[4]=(v[0]&0x7f00)|((v[1]>>8)&127)|((flags&1)<<15)|((flags&2)<<6);
    out[5]=(v[2]&0x7f00)|((v[4]>>8)&127)|((flags&4)<<13)|((flags&8)<<4);
    out[6]=((dest==86?127:128+dest)<<8)|((v[12]>>8)&127)|((flags&16)<<3);
    out[7]=(v[7]&32767)|(v[5]?32768:0);
    s[28]=((v[10]>>8)&127)|((flags&32)<<2);
    s[29]=((v[11]>>8)&127)|((flags&64)<<1);
    s[354]=((v[15]>>8)&127)|(flags&128);
    return out;
}
static inline void pulse_unpack(u16 *v,const u8 *s){
    u32 k;
    for(k=8;k<20;k++)v[k]=ext_default[k];
    /* An erased lane is not an HW70 record. In particular its padding
       at +354 would turn into RSET=1, DEP=127. Leave the marker invalid
       so the loader drops a stale live row for the previous sound. */
    if(v[6]==0xffff && s[354]==0xff){
        for(k=0;k<8 && v[k]==0xffff;k++){}
        if(k==8)return;
    }
    if((v[6]&0xff80)==0xd600){
        /* Keep the same gain at the old 1/3 and 2/3 positions. */
        static const u8 expand[4]={7,10,12,15};
        for(k=0;k<16;k++){
            u32 level=(v[k>>2]>>((k&3)*2))&3,shift=(k&3)*4;
            if(!shift)v[16+(k>>2)]=0;
            v[16+(k>>2)]|=(u16)(expand[level]<<shift);
        }
        v[8]=(v[4]&7)<<8;v[9]=(((v[4]>>4)&15)+1)<<8;
        v[10]=(v[5]&16256)<<1;v[11]=(v[5]&127)<<8;
        v[14]=(v[5]&16384)?256:0;v[15]=(v[6]&127)<<8;
        for(k=0;k<5;k++)v[k]&=0xff00;
        v[5]=(v[5]&32768)?256:0;v[6]=0x2300;
        return;
    }
    u32 code=v[6]>>8;
    if(code<127)return;
    for(k=0;k<4;k++)v[16+k]=v[k];
    u32 flags=(v[4]>>15)|((v[4]>>6)&2)|((v[5]>>13)&4)|((v[5]>>4)&8)
             |((v[6]>>3)&16)|((s[28]>>2)&32)|((s[29]>>1)&64)|(s[354]&128);
    v[0]=v[4]&0x7f00;v[1]=(v[4]&127)<<8;v[2]=v[5]&0x7f00;
    v[3]=(code==127?86:code&127)<<8;v[4]=(v[5]&127)<<8;
    v[5]=v[7]>>15?256:0;v[7]&=32767;
    v[8]=(flags&7)<<8;v[9]=(1+((flags>>3)&15))<<8;
    v[10]=(s[28]&127)<<8;v[11]=(s[29]&127)<<8;
    v[12]=(v[6]&127)<<8;v[6]=0x2300;
    v[14]=(flags&128)?256:0;v[15]=(s[354]&127)<<8;
}
