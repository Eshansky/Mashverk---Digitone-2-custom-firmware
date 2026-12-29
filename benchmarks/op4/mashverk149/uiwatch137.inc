static int follow_dirty137(void){
    volatile FDisplay137 *m=FD137;
    if(!m->shown)return 0;
    unsigned src=m->source-1;
    if(src>=16){
        if(src>=32)return 0;
        volatile u32 *x=(volatile u32 *)0x4689f000u;
        u32 now=T137;
        if(x[0]!=m->stamp){m->deadline=now;m->stamp=x[0];}
        if(now-m->at<60u)return 0;
        unsigned q=x[28]==src-16 && now-m->deadline<112u ? x[30]:0;
        if(q>15)q=0;
        if(q!=m->height){m->peak=q;return 1;}
        m->at=now;
        return 0;
    }
    u32 now=T137,stamp=*(volatile u32*)0x4689f000u;
    if(stamp!=m->stamp){m->stamp=stamp;m->deadline=now;}
    u32 z=now-m->deadline>=75u?0u:((volatile unsigned short *)0x4689f008u)[src];
    if(z>m->peak)m->peak=z;
    if(now-m->at<75u)return 0;
    if(bars137(m->peak)!=m->height){m->shown=0;return 1;}
    m->at=now;m->peak=0;return 0;
}
