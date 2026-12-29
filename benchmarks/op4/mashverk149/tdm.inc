/* Only the ISR owns the packet, sequence number and cursor. A packet
   already in flight must be acked even if its source is deleted. */
static u32 __attribute__((section(".tdm126"))) seq,sample_at,wait_blocks,active109,packet_rev,advance109;
static unsigned short __attribute__((section(".tdm126"))) pkt109[256];
static inline void unit(volatile u32 *t,u32 k,u32 x){
    t[(k>>3)*16+8+(k&7)]=0xa50000u|(x&65535);
}
#include "fastload131.inc"
#include "link144.inc"
__attribute__((section(".first"))) void twin_tdm(u32 h,u32 ack){
    if(h>1)return;
    volatile u32 *t=(volatile u32 *)(0x4e6e0100u+(h<<11));
    u32 magic=t[8];
    if(magic==0xa56a71u || magic==0xa56b72u || magic==0xa54b44u)t[8]=0;
    u32 wt_send=wt_job==1;
    if(send144(t,!mutating&&(wt_send||dirty109[0]||dirty109[1])))return;
    if(mutating||(!wt_send&&!(dirty109[0]|dirty109[1])))return;
    if(!seq)seq=1;
    if(!checked147 && cy.mode!=READY128){
        stream131(t,ack,wt_send);
        return;
    }
    if(active109){
        if(ack!=seq){
            if(wait_blocks){wait_blocks--;return;}
            goto send;
        }
        u32 k=active109-1;
        seq=seq==65535?1:seq+1;
        active109=0;
        if(k>=64){
            sample_at+=advance109;
            if(sample_at>=(pending.size-64)/2){sample_at=0;wt_job=2;return;}
            active109=k+1;
        }else{
        if(packet_rev!=rev109[k]){sample_at=0;return;}
        sample_at+=advance109;
        if(!bank.files[k].size || sample_at>=(bank.files[k].size-64)/2){
            dirty109[k>>5]&=~(1u<<(k&31));
            if(bank.files[k].size){ready109[k]=1;ready_count++;}
            shown109++;sample_at=0;return;
        }
        active109=k+1;
        }
    }else if(wt_send){active109=65+target_slot;}else{
        u32 k=dirty109[0]?0:32;
        u32 bits=dirty109[k>>5];
        while(!(bits&1)){bits>>=1;k++;}
        active109=k+1;
    }
    u32 n=active109-1;
    const file *f=n>=64?&pending:bank.files+n;
    u32 frames=f->size?(f->size-64)/2:0;
    if(n<64)packet_rev=rev109[n];
    advance109=frames-sample_at;
    if(advance109>248)advance109=248;
    const unsigned short *p=(const unsigned short *)((n>=64?STAGE109:POOL+f->offset)+64)+sample_at;
    /* SHARC clears the directory at offset zero and only publishes after
       the final sample. A DELETE sends one zero-filled start packet, waits
       for its ACK and stops. The next upload always starts at offset zero. */
    if(n>=64)frames=(wt_gain<<8)|(f->size==WT_INVALIDATE?1:frames>>11);
    u32 header[7]={0x6a71,seq,n,frames&65535,frames>>16,sample_at&65535,sample_at>>16};
    u32 sum=0x1d0f;
    for(u32 j=0;j<7;j++){sum+=header[j];pkt109[j]=header[j];}
    for(u32 j=0;j<248;j++){
        u32 v=j<advance109?p[j]:0;sum+=v;pkt109[j+7]=v;
    }
    pkt109[255]=sum;
send:
    wait_blocks=7;
    for(u32 j=0;j<256;j++)unit(t,j,pkt109[j]);
}
