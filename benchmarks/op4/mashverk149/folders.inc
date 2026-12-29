/* Explore uses absolute paths, Drop adds its dated transfers-NNNNNN path.
 * Reject unknown/nested destinations. Never decide the bank from sample length.
 * Only numbered HW128 imports are allowed without an explicit folder. */
enum { INVALID_DIR, ROOT_DIR, TWIN_DIR, CYCLE_DIR, DROP_DIR };
static u32 folder(const u8 *p,u32 n){
    if(n && p[n-1]=='/')n--;
    if(!n)return ROOT_DIR;
    if(n==5 && same(p,(const u8*)"/TWIN",5))return TWIN_DIR;
    if(n==6 && same(p,(const u8*)"/CYCLE",6))return CYCLE_DIR;
    if(n==17 && same(p,(const u8*)"/transfers-",11)){
        for(u32 j=11;j<17;j++)if(p[j]<'0'||p[j]>'9')return INVALID_DIR;
        return DROP_DIR;
    }
    return INVALID_DIR;
}
static u32 parse_file(const u8 **k,u32 *m,const u8 *p,u32 n){
    *m=keylen(k,p,n);
    if(!*m || *p!='/')return INVALID_DIR;
    return folder(p,(u32)(*k-p));
}
static u32 entry(u8 *a,u32 sum,u32 size,u8 kind,const u8 *name){
    u32 n=length(name)+1;
    put32(a,sum);put32(a+4,size);a[8]=0;a[9]=kind;cp(a+10,name,n);
    return 10+n;
}
static int is_tag(const u8 *k,u32 n){
    return n>=12 && k[0]=='W' && k[1]=='T' && k[5]=='-' && k[11]=='-';
}
static u32 find_wave(const u8 *k,u32 m){
    if(is_tag(k,m)){
        u32 ix=number(k+2,3);
        if(ix && ix<=128 && wt[ix-1].size && same(k,wt[ix-1].name,m+1))return ix;
        return 0;
    }
    if(m>51)return 0;
    u32 first=0;
    for(u32 i=0;i<128;i++)
        if(wt[i].size && same(k,wt[i].name+12,m+1)){
            if(first)return 129; /* ambiguous unnumbered name */
            first=i+1;
        }
    return first;
}
/* Explore can display the library before the receiver has published its
 * first table. Advertise a status row instead of a writable-looking bank.
 * This is a directory record only. It is never accepted by parse_file().
 * Refresh on a cached path (including /CYCLE) must also show this state.
 * Do not wait for the DSP in the MIDI worker. */
static u32 loading_row(u8 *a,u32 mode){
    const u8 *title=(const u8 *)(mode==WAIT128 ?
        "LOADING TWIN 000 - REFRESH" : "LOADING CYCLE 000 - REFRESH");
    u32 count=mode==WAIT128 ? ready_count : wt_count;
    u32 end=entry(a,0,0,'D',title);
    u8 *digits=a+end-sizeof(" - REFRESH");
    for(u32 j=0;j<3;j++){
        *--digits='0'+count%10;
        count/=10;
    }
    return end;
}
static u32 listing(u8 *a,const u8 *d,u32 n){
    /* Transfer can append padding AFTER the path terminator on READ_DIR. */
    u32 z=0,end=0;
    while(z<n&&d[z])z++;
    if(z==n || z>32)return 0;
    u32 dir=folder(d,z);
    u32 mode=cy.mode;
    if((dir==ROOT_DIR||dir==CYCLE_DIR||dir==TWIN_DIR) &&
       (mode==WAIT128||mode==HEAD128||mode==LOAD128))
        return loading_row(a,mode);
    if(dir==ROOT_DIR || dir==CYCLE_DIR || dir==TWIN_DIR){
        if(!checked147){
            const u8 *t=(const u8 *)(job==CHECK?"CHECK TWIN 000 - REFRESH":"CHECK CYCLE 000 - REFRESH");
            u32 pct=job==CHECK?progress*100/SCANS:cy.checked*100/(CHECKS*2);
            u32 l=entry(a,0,0,'D',t);u8 *p=a+l-sizeof(" - REFRESH");
            for(u32 i=0;i<3;i++){*--p='0'+pct%10;pct/=10;}
            return l;
        }
        if(dir==TWIN_DIR && !can_read() && !empty_twin147())
            return entry(a,0,0,'D',(const u8 *)"TWIN BLOCKED");
        if(dir==CYCLE_DIR && mode==BLOCK128)
            return entry(a,0,0,'D',(const u8 *)"CYCLE BLOCKED");
    }
    if(dir==ROOT_DIR){
        end=entry(a,0,0,'D',(const u8*)"CYCLE");
        return end+entry(a+end,0,0,'D',(const u8*)"TWIN");
    }
    if(dir==TWIN_DIR && can_read()){
        for(u32 j=0;j<SLOTS;j++){
            const file *f=bank.files+j;
            if(f->size)end+=entry(a+end,f->sum,f->size,'F',f->key);
        }
    }else if(dir==CYCLE_DIR){
        for(u32 j=0;j<128;j++){
            const wt_record *f=wt+j;
            if(!f->size)continue;
            /* HW128 permits several numbered entries with the same title.
               Show the full key for these, so they remain distinguishable. */
            const u8 *name=f->name+12;
            if(find_wave(name,length(name))!=j+1)name=f->name;
            end+=entry(a+end,f->checksum,f->size,'F',name);
        }
    }
    return end;
}
_Static_assert(128*(10+64)<=MAX_RPC-5,"folder listing");
static void canonical(u8 *out,u32 ix,const u8 *k,u32 m){
    cp(out,(const u8*)"WT000-10000-",12);
    for(u32 j=5;j>2;){out[--j]='0'+ix%10;ix/=10;}
    cp(out+12,k,m+1);
}
static int twin_active(void){
    return can_append() && job==MOUNT && geom() && checked147 && !wt_job;
}
static u32 start(u8 *a,const u8 *d,u32 n){
    if(n<6)return fail(a,"Length");
    if(!checked147 || wt_job)return fail(a,"Checking banks - refresh");
    const u8 *k=0;
    u32 m,size=get32(d),dir=parse_file(&k,&m,d+4,n-4);
    if(!dir)return fail(a,"Use /CYCLE or /TWIN");
    u32 ix=0,gain=10000;
    if(dir==TWIN_DIR){
        if(!twin_open147())return fail(a,"TWIN read only");
        if(!valid_size(size))return fail(a,"Mono, max 5 sec");
        ix=lookup(k,m);
        if(!ix)for(u32 i=0;i<SLOTS;i++){
            if(bank.files[i].size)continue;
            if(!ix)ix=i+1;
            if(same(bank.files[i].key,k,m+1)){ix=i+1;break;}
        }
        if(!ix)return fail(a,"TWIN full");
        if(span(size)>CAPACITY-bank.used+span(bank.files[ix-1].size))return fail(a,"TWIN RAM full");
    }else{
        if(!cycle_open147())return fail(a,"CYCLE read only");
        if(cy.mode!=READY128 && dir!=CYCLE_DIR)return fail(a,"First import in /CYCLE");
        if(dirty109[0]||dirty109[1]||phase==LOADING)return fail(a,"Wait for DSP");
        if(size<4160||size>262208||(size-64)%4096)return fail(a,"1..64 x 2048 samples");
        if(is_tag(k,m)){
            ix=number(k+2,3);gain=number(k+6,5);
            if(m<13||!ix||ix>128||gain<10000)return fail(a,"Invalid WT tag");
        }else{
            if(dir!=CYCLE_DIR)return fail(a,"Explore: /CYCLE or /TWIN");
            if(m>51)return fail(a,"CYCLE name too long");
            ix=find_wave(k,m);
            if(ix>128)return fail(a,"Ambiguous title");
            if(!ix)for(u32 i=0;i<128;i++){
                if(!wt[i].size && !cy.damaged[i] && cy.seq[i]!=~0u){ix=i+1;break;}
            }
            if(!ix)return fail(a,"CYCLE full");
        }
        if(cy.damaged[ix-1])return fail(a,"Damaged slot");
    }
    /* Publish the writer only after path, capacity and slot validation. */
    clear128(pending.key,64);
    sample_write=dir==TWIN_DIR;
    if(sample_write||is_tag(k,m))cp(pending.key,k,m+1);
    else canonical(pending.key,ix,k,m);
    pending.size=size;target_slot=ix-1;wt_gain=gain;
    bank.fill=0;bank.rx=~0u;if(!++bank.serial)bank.serial++;
    bank.token=bank.serial;return ack(a,bank.token,size);
}
/* A 64-byte internal descriptor has no PCM. The ISR sends only the
 * invalidation packet. Unlike an upload it can never publish a frame. */
enum { WT_INVALIDATE=64 };
static u32 delete_wave(u8 *a,const u8 *key,u32 m){
    if(!checked147||cy.mode!=READY128||wt_job||dirty109[0]||dirty109[1]||
       phase==LOADING||bank.token)return fail(a,"Bank busy");
    u32 ix=find_wave(key,m);
    if(!ix||ix>128)return fail(a,"Missing or ambiguous");
    u32 k=ix-1;
    if(!wt_count||!wt[k].size||cy.damaged[k]||cy.seq[k]>=~0u-1u)
        return fail(a,"Slot unavailable");
    target_slot=k;
    if(!commit128(1)||!commit128(1))return fail(a,"CYCLE delete failed");
    bank.last_close=0;
    pending.size=WT_INVALIDATE;
    wt_gain=10000;
    wt_reply=(u32)request[0]*256+request[1];
    __asm__ volatile("":::"memory");
    wt_job=1;
    return ~0u;
}
static u32 delete_sample(u8 *a,const u8 *d,u32 n){
    const u8 *k=0;u32 m;
    u32 dir=parse_file(&k,&m,d,n);
    if(dir==CYCLE_DIR)return delete_wave(a,k,m);
    if(dir!=TWIN_DIR || !twin_active())return fail(a,"Delete in /CYCLE or /TWIN");
    u32 ix=lookup(k,m);
    if(!ix)return fail(a,"Not found");
    bank.token=bank.last_close=0;
    if(!commit109(ix-1,bank.files[ix-1].key,0,0))return fail(a,"TWIN delete failed");
    a[0]=1;return 1;
}
