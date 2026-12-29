/* One WT write transaction at a time. PCM goes through STAGE109 (RAM)
 * to the SHARC. Release the writer only after the last packet ACK. */
typedef struct {u32 size,checksum;u8 name[64];} wt_record;
static wt_record wt[128] __attribute__((section(".wtmeta")));
static volatile u32 wt_job;
static u32 wt_gain,wt_reply,wt_count,wt_used;
static u32 number(const u8 *p,u32 n){
 u32 v=0;
 for(u32 j=0;j<n;j++){if(p[j]<'0'||p[j]>'9')return 0;v=10*v+p[j]-'0';}
 return v;
}

/* 24 x 4 bits per frame in ColdFire RAM. Never persist the thumbnails. */
static volatile u8 previews[128][64][12] __attribute__((section(".preview131")));
static void preview131(u32 i,u32 n,const u8 *pcm){
    if(i>=128 || n<4160 || n>262208 || ((n-64)&4095))return;
    _Static_assert(2*((2048*23)/24)+1 < 4096-64,"thumbnail skips last packet");
    for(u32 f=0;f<(n-64)/4096;f++){
        const u8 *p=pcm+4096*f;
        for(u32 j=0;j<12;j++){
            unsigned a=p[2*((4096*j)/24)]^128,b=p[2*((4096*j+2048)/24)]^128;
            previews[i][f][j]=(a&240)|(b>>4);
        }
    }
}
#include "cycle_store.inc"

#include "first147.inc"
#include "folders.inc"
static u32 finish_wt(u8 *a){
 if(wt_job!=2)return 0;
 wt_record *r=wt+target_slot;
 if(pending.size==WT_INVALIDATE){
  wt_used-=r->size;
  wt_count--;
  r->size=0;
  __asm__ volatile("":::"memory");
  r->checksum=0;
  clear128(r->name,sizeof(r->name));
  pending.size=0;
  shown109++;
  request[0]=wt_reply>>8;request[1]=wt_reply;request[4]=0x20;
  a[0]=1;return 1;
 }
 if(!r->size)wt_count++;
 wt_used-=r->size;wt_used+=pending.size;
 preview131(target_slot,pending.size,STAGE109+64);r->checksum=~bank.rx;cp(r->name,pending.key,64);
 __asm__ volatile("":::"memory");r->size=pending.size;
 bank.last_close=bank.token;bank.last_size=r->size;bank.token=0;
 request[0]=wt_reply>>8;request[1]=wt_reply;request[4]=0x41;
 shown109++;
 return ack(a,bank.last_close,bank.last_size);
}
