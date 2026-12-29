/* Only used at mount, where host editing is disabled and published PCM is
   immutable. SHARC accepts exactly its next sequence, including on wrap.
   The return link carries the last contiguous ACK. Never cross a file
   boundary before it arrives. A gap replays from the oldest missing packet. */
enum { WINDOW131=6, WORDS131=360 };
static u32 __attribute__((section(".tdm126"))) outstanding131, cursor131;
static void stream131(volatile u32 *t,u32 ack,u32 wt_send){
    if(!active109){
        u32 first=dirty109[0]&q132.base[0],second=dirty109[1]&q132.base[1];
        if(!(first|second) && !(wt_send && (q132.base[2+(target_slot>>5)]&(1u<<(target_slot&31))))){
            first=dirty109[0]&q132.track[0];second=dirty109[1]&q132.track[1];
        }
        if(wt_send && !(first|second))active109=65+target_slot;
        else{
            u32 k=first?0:second?32:dirty109[0]?0:32;
            u32 mask=(first|second)?(k?second:first):dirty109[k>>5];
            if(!mask)return;
            while(!(mask&1)){mask>>=1;k++;}
            active109=k+1;
        }
        sample_at=0;
        outstanding131=cursor131=0;
        wait_blocks=10;
    }
    u32 n=active109-1;
    const file *f=n>=64?&pending:bank.files+n;
    u32 frames=(f->size-64)/2;
    u32 distance=ack>=seq?ack-seq:65535-seq+ack;
    if(ack && distance<outstanding131){
        u32 count=distance+1;
        seq=ack==65535?1:ack+1;
        outstanding131-=count;
        cursor131=cursor131>count?cursor131-count:0;
        sample_at+=count*WORDS131;
        wait_blocks=10;
        if(sample_at>=frames){
            active109=sample_at=outstanding131=cursor131=0;
            if(n>=64)wt_job=2;
            else{
                dirty109[n>>5]&=~(1u<<(n&31));
                ready109[n]=1;ready_count++;shown109++;
            }
            return;
        }
    }else if(outstanding131){
        if(!wait_blocks){cursor131=0;wait_blocks=10;}
        else wait_blocks--;
    }
    u32 at=sample_at+cursor131*WORDS131;
    if(cursor131>=WINDOW131 || at>=frames)return;
    u32 serial=seq+cursor131;
    if(serial>65535)serial-=65535;
    u32 code=n>=64?((wt_gain<<8)|(frames>>11)):frames;
    u32 header[7]={0x6b72,serial,n,code&65535,code>>16,at&65535,at>>16};
    u32 sum=0x1d0f,weighted=0,len=frames-at;
    const unsigned short *pcm=(const unsigned short *)(n>=64?
        STAGE109+pending.offset:POOL+f->offset+64)+at;
    _Static_assert(PAGE132/2%WORDS131==32,"last packet is stored separately");
    if(n>=64 && at==PAGE132/2-32)pcm=q132.tail[pending.offset/PAGE132];
    for(u32 j=0;j<7;j++){
        sum+=header[j];weighted+=sum;unit(t,j,header[j]);
    }
    unit(t,7,0xc31d);
    /* 30 rows, 8 x 24 bits each. Two words carry three whole PCM16 values. */
    /* Full packet: no per-sample bounds checks, no row arithmetic inside
       a triplet. Only the last partial packet needs zero extension. */
    if(len>=WORDS131){
        for(volatile u32 *row=t+24;row<t+504;row+=16){
            for(u32 q=0;q<8;q+=2){
                u32 a=*pcm++,b=*pcm++,c=*pcm++;
                sum+=a;weighted+=sum;sum+=b;weighted+=sum;sum+=c;weighted+=sum;
                row[q]=a|((b&255)<<16);
                row[q+1]=c|((b&0xff00)<<8);
            }
        }
    }else{
        for(u32 j=0;j<120;j++){
            u32 k=j*3, a=k<len?pcm[k]:0, b=k+1<len?pcm[k+1]:0, c=k+2<len?pcm[k+2]:0;
            sum+=a;weighted+=sum;sum+=b;weighted+=sum;sum+=c;weighted+=sum;
            u32 r=24+((j>>2)<<4)+2*(j&3);
            t[r]=a|((b&255)<<16);
            t[r+1]=c|((b&0xff00)<<8);
        }
    }
    unit(t,248,sum);unit(t,249,sum>>16);
    unit(t,250,weighted);unit(t,251,weighted>>16);
    unit(t,252,0xa13d);unit(t,253,0x4b93);unit(t,254,0xc2d1);unit(t,255,0x384b);
    cursor131++;
    if(cursor131>outstanding131)outstanding131=cursor131;
}
