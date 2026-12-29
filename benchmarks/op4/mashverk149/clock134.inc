/* Screen state only. Periods and trigger stamps use the OS 1.5 kHz clock. */
#define DATA134 __attribute__((section(".data")))
volatile u32 cy_watch134 DATA134=0,cy_hit134 DATA134=0;
static u32 cy_drawn134 DATA134=0,cy_seen134 DATA134=0;
static int cy_painted134 DATA134=0;
static int cy_moving134 DATA134=0;
static int cy_title134 DATA134=0;
static void banner134(void *c);
static int cy_dirty134(void){
    extern u32 smp_knob_at;
    if(cy_title134&&FRAMES_NOW-smp_knob_at>=1500u){cy_title134=0;return 1;}
    if(!cy_watch134)return 0;
    if(!cy_moving134 && cy_hit134==cy_seen134)return 0;
    if(FRAMES_NOW-cy_drawn134<PH_REDRAW)return 0;
    cy_moving134=0;
    return 1;
}
