/* HW109. Fixed extent for this geometry only. No variable LBA from the wire.
 * A dormant, foreign, partly provisioned or damaged bank never takes uploads.
 * All writes are synchronous requests from USB. Panel and audio cannot write. */
#define MMC_WRITE ((int (*)(u32,u32,const void*))0x4012c780u)
#define OLD_POLL ((int (*)(void *))UI_POLL134)
enum { BASE=0x5dc000u, SPAN=2*COUNT*SIDE, END=BASE+SPAN,
       EXPECT=48340992u, SCANS=SPAN/STORE_STEP, TOTAL=SCANS+2*COUNT,
       UNKNOWN=0, EMPTY=1, CHECK=2, MARK=3, MOUNT=4, STOPPED=5 };
_Static_assert(BASE==0x5d8000+0x4000 && END==0x600000-0x4000,"extent");
_Static_assert(SIDE%STORE_STEP==0 && STORE_STEP==128,"scan");
static volatile u32 job,progress;

static int geom(void){return READY==1 && SECTORS==EXPECT;}
static int range(u32 s,u32 count,const u8 *b){
    return b==w.buf && count && count<=STORE_STEP && s<SPAN &&
        count<=SPAN-s && BASE+s>=BASE && BASE+s<=END-count && geom();
}
static int dev_read(u32 s,u32 n,u8 *b){
    if(!range(s,n,b))return -1;
    return MMC_READ(BASE+s,n*SEC,b);
}
/* Single eMMC write site. Separate, non-overlapping label and payload ranges. */
static int dev_write(u32 s,u32 n,u8 *b){
    if(!range(s,n,b))return -1;
    if(job==MARK && phase==DETACHED && progress>=SCANS && progress<TOTAL){
        if(n!=1 || s!=(TOTAL-progress)*SIDE-1 || writer_slot || !bank.token ||
           !sample_write || bank.fill!=pending.size)return -1;
    }else{
        if(job!=MOUNT||phase!=ACTIVE||!writer_slot||writer_slot>COUNT)return -1;
        u32 off=s%SIDE;
        if(s/(2*SIDE)!=writer_slot-1 || off+n>SIDE-1 || (!off && n!=1))return -1;
    }
    return MMC_WRITE(BASE+s,n*SEC,b);
}
static int barrier(void){return geom()?0:-1;}
static const io bus={dev_read,dev_write,barrier};
static int zeroes(const u8 *p,u32 bytes){
    /* Aligned scan over eMMC buffers. The short tail also serves byte arrays. */
    if(!((u32)p&3))while(bytes>=32){
        const word133 *v=(const word133 *)p;
        if(v[0]|v[1]|v[2]|v[3]|v[4]|v[5]|v[6]|v[7])return 0;
        p+=32;bytes-=32;
    }
    while(bytes>=4){if(get32(p))return 0;p+=4;bytes-=4;}
    while(bytes--)if(*p++)return 0;
    return 1;
}
static int marked(const u8 *b,u32 i){
    return get32(b)==0x54574431u&&get32(b+4)==i&&get32(b+8)==~i&&
        get32(b+12)==~update(~0u,b,12)&&zeroes(b+16,SEC-16);
}
static void open_volume(void){
    if(!mount_start(&bus)){job=STOPPED;return;}
    job=MOUNT;
}
void auto_read(void){
    if(job==UNKNOWN){
        if(!READY)return;
        if(!geom()||dev_read(SIDE-1,1,w.buf)){job=STOPPED;return;}
        if(zeroes(w.buf,SEC)){job=EMPTY;return;}
        if(!marked(w.buf,0)){job=STOPPED;return;}
        open_volume();
    }else if(job==MOUNT && phase==LOADING)mount_tick();
}
static void flush_wt(void);
static void prepare147(void);
static int priority_active132(void);
#include "exchange136.h"
#include "mode136.inc"
int twin_poll(void *screen){
    int dirty=OLD_POLL(screen);
    scan136();
    q132.read_twin=0;
    if(phase==LOADING || job==UNKNOWN || priority_active132())select132();
    auto_read();flush_wt();prepare147();
    return dirty;
}
static u32 manage(u8 *a,const u8 *d,u32 n){
    if(n==8 && same(d,(const u8*)"TWIN109?",8)){
        /* Pure status. */
    }else return fail(a,"Invalid command");
    a[0]=1;cp(a+1,(const u8*)"TWIN109!",8);
    put32(a+9,job);put32(a+13,phase);put32(a+17,progress);put32(a+21,TOTAL);
    put32(a+25,bank.count);put32(a+29,ready_count);put32(a+33,bank.used);
    put32(a+37,SECTORS);put32(a+41,index0);
    u32 masks[2]={0,0};
    for(u32 j=0;j<SLOTS;j++)if(bank.files[j].size)masks[j>>5]|=1u<<(j&31);
    put32(a+45,masks[0]);put32(a+49,masks[1]);return 53;
}
