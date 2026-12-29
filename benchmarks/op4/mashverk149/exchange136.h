/* Single writer per field. The two interrupt contexts publish complete word
 * arrays before advancing the frame counter. The sequencer is read in poll. */
typedef struct {
    volatile u32 stamp,busy;
    volatile unsigned short level[16];
    volatile u32 seq,kit,thru,gated,valid;
} Exchange136;
#define X136 ((Exchange136 *)0x4689f000u)
