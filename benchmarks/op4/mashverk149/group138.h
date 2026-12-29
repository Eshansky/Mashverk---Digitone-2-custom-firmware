/* BUS-only hidden SYN words 33..35. Unmarked sounds retain a single SRC.
   Store both octets as fractions. Commit byte 86 last. */
static inline u32 group138_extra(const volatile u8 *s){
    unsigned a=s[89],b=s[91];
    if(s[86]!=0x47||s[87]!=0x42||s[88]!=0x21||s[90]!=((a+17*b+53)&127))return 0;
    return a|(b<<8);
}
static inline u32 group138_allow(u32 kit,u32 dest,u32 mask){
    u32 m=mask & 65535u & ~(1u<<dest);
    for(unsigned t=0;t<16;t++){
        if(!(m&(1u<<t)))continue;
        u8 n=*(const volatile u8 *)(kit+52+1163*t+222);
        if(n==4 || n==19 || n>21)m&=~(1u<<t);
    }
    return m;
}
