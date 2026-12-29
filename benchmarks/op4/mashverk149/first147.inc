/* First import, HW147. The poll task can read, never create labels.
 * Both scanners finish before admitting a USB writer, keeping the eMMC
 * scratch pages and the two styles of SHARC transfer mutually exclusive.
 * No new disk format for a blank drive and no writes to the old sampler. */
static volatile u32 checked147 __attribute__((section(".check147")));

static void probe_twin147(void){
    if(job!=CHECK || phase!=DETACHED || progress>=SCANS || !geom()){
        job=STOPPED;return;
    }
    u32 s=progress*STORE_STEP, bytes=STORE_STEP*SEC;
    if(dev_read(s,STORE_STEP,w.buf)){job=STOPPED;return;}
    if((s+STORE_STEP)%SIDE==0){
        bytes-=SEC;
        /* A power cut during initial labelling may leave a clean suffix. */
        if(!zeroes(w.buf+bytes,SEC) && !marked(w.buf+bytes,s/SIDE)){
            job=STOPPED;return;
        }
    }
    if(!zeroes(w.buf,bytes)){job=STOPPED;return;}
    if(++progress==SCANS)job=MARK;
}
static void prepare147(void){
    if(checked147)return;
    if(job==UNKNOWN || phase==LOADING || priority_active132() || wt_job ||
       dirty109[0] || dirty109[1] || q132.read_twin)return;
    if(job==EMPTY && phase==DETACHED){progress=0;job=CHECK;}
    if(cy.mode==OFF128){cy.checked=0;cy.mode=VERIFY128;}
    /* At most one 64 KiB page per idle poll. Active banks skip both passes. */
    if(job==CHECK){probe_twin147();return;}
    if(cy.mode==VERIFY128){check_next128(cy.checked);return;}
    __asm__ volatile("":::"memory");
    checked147=1;
}
static int empty_twin147(void){
    return job==MARK && phase==DETACHED && progress==SCANS &&
           !bank.count && !bank.used && !writer_slot;
}
static int closing147(void){
    return checked147 && geom() && bank.token && pending.size &&
           bank.fill==pending.size && !wt_job;
}
static int label_twin147(void){
    if(!closing147() || !sample_write || target_slot>=COUNT ||
       !valid_size(pending.size) || !empty_twin147())return 0;
    /* Write the mount sentinel (side zero) LAST. All 128 records must
     * survive readback. Never erase, repair or overwrite a foreign sector. */
    while(progress<TOTAL){
        u32 i=TOTAL-1-progress,s=(i+1)*SIDE-1;
        u8 *b=w.buf;
        if(dev_read(s,1,b))goto stop;
        if(!marked(b,i)){
            if(!zeroes(b,SEC))goto stop;
            put32(b,0x54574431u);put32(b+4,i);put32(b+8,~i);
            put32(b+12,~update(~0u,b,12));
            if(dev_write(s,1,b)||dev_read(s,1,b)||!marked(b,i))goto stop;
        }
        ++progress;
    }
    /* Fresh BSS, every file header and payload verified empty. Do not
     * restart the PCM loader on top of the pending, verified first WAV. */
    volume.rd=bus.rd;volume.wr=bus.wr;volume.sync=bus.sync;
    index0=COUNT;job=MOUNT;phase=ACTIVE;
    return 1;
stop:
    job=STOPPED;return 0;
}
static int label_cycle147(void){
    if(!closing147() || sample_write || target_slot>=128 || wt_count ||
       pending.size<4160 || pending.size>262208 || (pending.size-64)%4096 ||
       cy.mode!=CLEAN128 || cy.checked!=2*CHECKS)return 0;
    if(!enable128())return 0;
    cy.slot=128;
    return 1;
}
static int twin_open147(void){
    return checked147 && geom() && !wt_job &&
        ((job==MOUNT && can_append()) || empty_twin147());
}
static int cycle_open147(void){
    return checked147 && geom() && !wt_job &&
        ((cy.mode==READY128 && cy.marks==3) ||
         (cy.mode==CLEAN128 && cy.checked==2*CHECKS));
}
