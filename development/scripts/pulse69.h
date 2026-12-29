/* Two words encode 16 step levels. STEP selects an editor cursor, never a sound value. */
extern u32 pulse_cursor;
static inline int pulse_level(u32 sound,u32 k){
    return (ext_get(sound,12+(k>>3))>>((k&7)*2))&3;
}
static inline u16 pulse_read(u32 sound,u32 slot){
    if(slot==113)return (pulse_cursor+1)<<8;
    if(slot==114)return pulse_level(sound,pulse_cursor)<<8;
    return ext_get(sound,slot-101);
}
static inline void pulse_set(u32 sound,u32 value){
    u32 column=12+(pulse_cursor>>3),shift=(pulse_cursor&7)*2;
    u16 old=ext_get(sound,column);
    ext_set(sound,column,(old & ~(3u<<shift))|(((value>>8)&3)<<shift));
}
/* Keep the original eight-word lane when the gate is untouched. Otherwise,
   share unused fractions of 7-bit parameters. Preserve signed MOD depth. */
static inline const u16 *pulse_pack(u16 *out,const u16 *v){
    u32 i;
    for(i=8;i<16 && v[i]==ext_default[i];i++){}
    if(i==16)return v;
    for(i=0;i<4;i++)out[i]=(v[i]&0xff00)|((v[12+(i>>1)]>>(8*(i&1)))&255);
    out[4]=(v[4]&0xff00)|((v[8]>>8)&15)|(((v[9]>>8)-1)<<4&240);
    out[5]=(v[5]?32768:0)|(v[14]?16384:0)|((v[10]>>1)&16256)|((v[11]>>8)&127);
    out[6]=0xd600|((v[15]>>8)&127);out[7]=v[7];
    return out;
}
static inline void pulse_unpack(u16 *v){
    u32 k;
    for(k=8;k<16;k++)v[k]=ext_default[k];
    if((v[6]&0xff80)!=0xd600)return;
    v[12]=(v[0]&255)|(v[1]<<8);v[13]=(v[2]&255)|(v[3]<<8);
    v[8]=(v[4]&15)<<8;v[9]=(((v[4]>>4)&15)+1)<<8;
    v[10]=(v[5]&16256)<<1;v[11]=(v[5]&127)<<8;
    v[14]=(v[5]&16384)?256:0;v[15]=(v[6]&127)<<8;
    for(k=0;k<5;k++)v[k]&=0xff00;
    v[5]=(v[5]&32768)?256:0;v[6]=0x2300;
}
