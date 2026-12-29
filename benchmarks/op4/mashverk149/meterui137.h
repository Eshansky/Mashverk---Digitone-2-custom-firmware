/* UI-only words in the second half of the reserved 128-byte meter mailbox.
   Written and read on the display task. Audio publishes level[] as before. */
typedef struct {u32 shown,source,height,at,stamp,deadline,peak;} FDisplay137;
#define FD137 ((volatile FDisplay137 *)0x4689f040u)
#define T137 (*(volatile u32*)0x4058e8d4u)
static inline u32 bars137(u32 v){
    /* Piecewise display scale. Preserve low-level activity without floating point. */
    return v>=16384?7+((v-16384)>>13):v>=4096?4+((v-4096)>>12):
           v>=512?2+((v-512)>>11):v>=64;
}
