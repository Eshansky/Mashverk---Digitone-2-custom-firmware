/* Mount only. All media buffers and PCM destinations are 4-byte aligned.
 * CRC of four consecutive bytes from one load, plus the original tail rule. */
static const u32 words133[4][256] __attribute__((aligned(32)))={
#include "crc_words133.inc"
};
typedef u32 word133 __attribute__((may_alias));
static inline u32 flip133(u32 x){
    return (x<<24)|((x&0xff00u)<<8)|((x>>8)&0xff00u)|(x>>24);
}
static u32 copy_crc133(u32 seed,u8 *dst,const u8 *src,u32 n){
    u32 x=flip133(seed);
    while(n>=4){
        u32 w=*(const word133 *)src;
        *(word133 *)dst=w;
        x^=w;
        x=words133[0][x&255]^words133[1][(x>>8)&255]^
          words133[2][(x>>16)&255]^words133[3][x>>24];
        src+=4;dst+=4;n-=4;
    }
    seed=flip133(x);
    if(n){cp(dst,src,n);seed=update(seed,src,n);}
    return seed;
}
