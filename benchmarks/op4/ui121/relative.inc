typedef int (*rw)(u32, u32, u8 *);
typedef struct { rw rd, wr; int (*sync)(void); } io;
enum { SEC=512, SIDE=1024, COUNT=64, LIMIT=480064, STORE_STEP=128 };
typedef struct { u32 gen, n, sum; u8 name[64]; } record;
typedef struct { u8 buf[STORE_STEP*SEC]; record r[2]; } work;
_Static_assert((LIMIT+SEC-1)/SEC+2<=SIDE, "sample overlaps label");
static u32 get(const u8 *s) {
    return (u32)s[0]<<24 | (u32)s[1]<<16 | (u32)s[2]<<8 | s[3];
}
static void put(u8 *p, u32 n) {
    p[0]=n>>24; p[1]=n>>16; p[2]=n>>8; p[3]=n;
}
static u32 crc(u32 c,const u8 *p,u32 n){return update(c,p,n);}
static u32 sector(u32 side) { return side*SIDE; }
static int valid_size(u32 n) { return n>=66 && n<=LIMIT && !(n&1); }
/* Distinguish an unrecognised disk or an I/O failure from a torn update. */
static int header(io *d, u8 *b, u32 side, record *r) {
    u32 s=sector(side);
    if(d->rd(s+SIDE-1,1,b) || get(b)!=0x54574431 || get(b+4)!=side ||
        get(b+8)!=~side || get(b+12)!=~crc(~0u,b,12)) return -1;
    if(d->rd(s,1,b)) return -1;
    r->gen=0;
    int tomb=get(b)==0x54574432;
    if((!tomb && get(b)!=0x54575331) || get(b+4)!=side || !get(b+8) ||
        (tomb ? (get(b+12)||get(b+16)) : !valid_size(get(b+12))) || !b[20] || b[83] ||
        get(b+508)!=~crc(~0u,b,508)) return 0;
    r->gen=get(b+8); r->n=get(b+12); r->sum=get(b+16);
    for(u32 i=0;i<64;i++) r->name[i]=b[20+i];
    return 0;
}
/* Returns -1 on a read failure, 0 on a bad record, 1 on success. */
static int verify(io *d, u8 *b, u32 side, record *r, u8 *out) {
    if(!r->gen) return 0;
    u32 acc=~0u, pos=0;
    while(pos<r->n) {
        u32 m=r->n-pos;
        if(m>STORE_STEP*SEC) m=STORE_STEP*SEC;
        if(d->rd(sector(side)+1+pos/SEC,(m+SEC-1)/SEC,b)) return -1;
        acc=crc(acc,b,m);
        if(out) for(u32 i=0;i<m;i++) out[pos+i]=b[i];
        pos+=m;
    }
    return ~acc==r->sum;
}
/* Only trust the latest complete version, including when selecting a write target. */
static int latest(io *d, work *w, u32 slot, u8 *out) {
    if(slot<1 || slot>COUNT) return -1;
    u32 side=(slot-1)*2;
    for(u32 i=0;i<2;i++) if(header(d,w->buf,side+i,w->r+i)) return -1;
    u32 top=w->r[1].gen>w->r[0].gen;
    for(u32 j=0;j<2;j++) {
        u32 i=top^j;
        int v=verify(d,w->buf,side+i,w->r+i,out);
        if(v<0) return -1;
        if(v) return (int)i;
    }
    return 2;
}
static int twin_save(u32 pass,u32 expected,io *d, work *w, u32 slot,const u8 *name,u32 len,const u8 *src,u32 n,const file *old) {
    if(!src || !name || !len || len>=64 || (n&&!valid_size(n))) return -1;
    for(u32 j=0;j<len;j++) if(!name[j]) return -1;
    int active=latest(d,w,slot,0);
    if(active<0)return -1;
    if(active==2){
        if(pass||old->size||old->key[0])return -1;
    }else{
        record *before=w->r+active;
        if(before->n!=(pass?n:old->size)||before->sum!=(pass?expected:old->sum)||
           !same(before->name,pass?name:old->key,pass?len+1:length(old->key)+1))return -1;
        if(before->gen>0xfffffffdu && !pass)return -1;
    }
    u32 gen=active==2?1:w->r[active].gen+1;
    if(!gen) return -1;
    u32 target=active==0, side=(slot-1)*2+target, s=sector(side);
    u8 *b=w->buf;
    for(u32 pos=0;pos<n;) {
        u32 m=n-pos;
        if(m>STORE_STEP*SEC) m=STORE_STEP*SEC;
        u32 count=(m+SEC-1)/SEC;
        for(u32 j=0;j<count*SEC;j++) b[j]=j<m?src[pos+j]:0;
        if(d->wr(s+1+pos/SEC,count,b)) return -1;
        pos+=m;
    }
    if(d->sync()) return -1;
    u32 sum=expected;
    record *r=w->r+target;
    r->gen=gen; r->n=n; r->sum=sum;
    if(verify(d,b,side,r,0)!=1) return -1;
    for(u32 j=0;j<SEC;j++) b[j]=0;
    put(b,n?0x54575331:0x54574432); put(b+4,side); put(b+8,gen); put(b+12,n); put(b+16,sum);
    for(u32 j=0;j<len;j++) b[j+20]=name[j];
    put(b+508,~crc(~0u,b,508));
    if(d->wr(s,1,b) || d->sync() || header(d,b,side,r) ||
       r->gen!=gen || r->n!=n || r->sum!=sum || !same(r->name,name,len+1)) return -1;
    return 0;
}
