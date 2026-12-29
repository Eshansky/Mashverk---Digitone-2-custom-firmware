/* HW109: stable physical slot, independent compact RAM extent.
 * The MIDI worker is the only writer. Never expose a partial edit to audio. */
enum { DETACHED, LOADING, ACTIVE, DEGRADED, FAULT };
static volatile u32 phase,mutating;
static work w __attribute__((aligned(32)));
static io volume;
static u32 index0,which,left,offset,acc,damage;
static file pending;
static u32 target_slot;
static u32 writer_slot __attribute__((section(".slots129")));
static u32 sample_write __attribute__((section(".slots129")));
static volatile u32 ready_count,shown109,ready109[SLOTS],dirty109[2],rev109[SLOTS];
#define STAGE109 ((u8*)0x47000000u)
_Static_assert(0x47000000u+MAX_FILE<0x47080000u,"staging");
_Static_assert((int)LIMIT==(int)MAX_FILE && (int)COUNT==(int)SLOTS,"ABI");
static int can_append(void){return phase==ACTIVE;}
static int can_read(void){return can_append()||phase==DEGRADED;}
static u32 span(u32 size){return (size+3u)&~3u;}
static void changed(u32 k){
    if(ready109[k]){ready109[k]=0;ready_count--;}
    rev109[k]++;dirty109[k>>5]|=1u<<(k&31);shown109++;
}
static void publish(u32 k,record *r){
    file *f=bank.files+k;
    f->offset=bank.used;f->size=r->n;f->sum=r->sum;
    cp(f->key,r->name,length(r->name)+1);
    if(r->n){
        bank.used+=span(r->n);
        bank.count++;
        mutating=1;__asm__ volatile("":::"memory");
        changed(k);
        __asm__ volatile("":::"memory");mutating=0;
    }
}
static int commit109(u32 k,const u8 *key,u32 n,u32 sum){
    if(k>=SLOTS||!can_append()||(!n&&!bank.files[k].size))return 0;
    u32 m=length(key);
    file *old=bank.files+k;
    writer_slot=k+1;
    for(u32 pass=0;pass<2;pass++){
        if(twin_save(pass,sum,&volume,&w,k+1,key,m,STAGE109,n,old)){
            writer_slot=0;phase=DEGRADED;return 0;
        }
    }
    writer_slot=0;
    /* TDM only reads the current packet or a complete extent. Keep the
       RAM pack out of the interrupt, and never move a logical slot. */
    mutating=1;__asm__ volatile("":::"memory");
    u32 prev=span(old->size),next=span(n),at=old->size?old->offset:bank.used;
    u32 *pool=(u32*)POOL;
    if(prev!=next){
        if(next<prev){
            for(u32 q=(at+prev)/4;q<bank.used/4;q++)pool[q-(prev-next)/4]=pool[q];
        }else{
            for(u32 q=bank.used/4;q>(at+prev)/4;q--)pool[q-1+(next-prev)/4]=pool[q-1];
        }
        for(u32 j=0;j<SLOTS;j++)
            if(bank.files[j].size&&bank.files[j].offset>at)bank.files[j].offset+=next-prev;
    }
    if(n)cp(POOL+at,STAGE109,n);
    if(!prev)bank.count++;
    if(!n)bank.count--;
    bank.used+=next-prev;
    if(old->key!=key)cp(old->key,key,m+1);
    old->size=n;old->offset=at;old->sum=sum;
    if(bank.rd==k+1)bank.rd=0;
    changed(k);
    __asm__ volatile("":::"memory");mutating=0;
    return 1;
}
static int mount_start(const io *d){
    if(phase!=DETACHED||bank.count||bank.token)return 0;
    volume.rd=d->rd;volume.wr=d->wr;volume.sync=d->sync;
    phase=LOADING;return 1;
}
static int host_name(const u8 *name){
    const u8 *k=0;u32 n=length(name);
    return n && n<64 && keylen(&k,name,n+1)==n && !lookup(name,n);
}
#include "priority133.inc"
#include "copy133.inc"
static void done_one(void){
    seen132(q132.next_sample);
    index0++;left=0;offset=0;
    if(index0==COUNT)phase=damage?DEGRADED:ACTIVE;
}
static u32 mount_tick(void){
    if(phase!=LOADING)return phase;
    if(!left){
        u32 k=pick132(0,2,BASE133);
        if(k>=64){
            if(defer_twin132(BASE133))return phase;
            k=pick132(0,2,HOT133);
        }
        if(k>=64){
            if(defer_twin132(HOT133))return phase;
            k=pick132(0,2,0);
        }
        if(k>=64)return phase=FAULT;
        q132.next_sample=k;
        q132.read_twin=1;u32 dirty=0;
        for(u32 i=0;i<2;i++){
            if(header(&volume,w.buf,q132.next_sample*2+i,&w.r[i]))return phase=FAULT;
            if(!w.r[i].gen)for(u32 j=0;j<SEC;j++)dirty|=w.buf[j];
        }
        which=w.r[1].gen>w.r[0].gen;
        if(!w.r[which].gen){
            if(dirty)damage=1;
            done_one();return phase;
        }
        if(dirty||!w.r[which^1].gen||w.r[0].sum!=w.r[1].sum||
           w.r[0].n!=w.r[1].n||!same(w.r[0].name,w.r[1].name,64))damage=1;
        left=2;offset=0;acc=~0u;
    }
    record *r=&w.r[which];
    if(r->gen&&!r->n){
        /* Logical deletion. A valid empty marker supersedes older audio. */
        cp(bank.files[q132.next_sample].key,r->name,64);done_one();return phase;
    }
    if(r->gen && span(r->n)<=CAPACITY-bank.used && host_name(r->name)){
        u32 n=r->n-offset;
        if(n>sizeof(w.buf))n=sizeof(w.buf);
        u8 *p=POOL+bank.used;
        q132.read_twin=1;
        if(volume.rd(sector(q132.next_sample*2+which)+1+offset/SEC,(n+SEC-1)/SEC,w.buf))
            return phase=FAULT;
        acc=copy_crc133(acc,p+offset,w.buf,n);
        offset+=n;
        if(offset<r->n)return phase;
        if(~acc==r->sum&&!p[0]&&!p[1]&&get32(p+4)==r->n-64&&get32(p+8)==48000){
            publish(q132.next_sample,r);done_one();return phase;
        }
    }
    damage=1;which^=1;offset=0;acc=~0u;
    if(!--left)done_one();
    return phase;
}
