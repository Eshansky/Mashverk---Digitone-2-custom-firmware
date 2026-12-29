/* TWIN persistence prototype. All storage is relative to a prechecked volume. */
#include <stdint.h>
typedef uint8_t u8;
typedef uint32_t u32;
#define LEGACY ((void (*)(const u8*,u32,u32))0x40126a0cu)
#define USB_SEND ((int (*)(const u8*,u32,void*,u32))0x401233f2u)
#define MMC_READ ((int (*)(u32,u32,void*))0x4012c59au)
#define READY (*(volatile u32*)0x4461b68cu)
#define SECTORS (*(volatile u32*)0x4461b6b0u)
#define POOL ((u8*)0x47080000u)
enum { SLOTS=64, CHUNK=32768, MAX_FILE=480064, CAPACITY=12*1024*1024,
       MAX_RPC=5+17+CHUNK, WIRE=7+(MAX_RPC*8+6)/7 };
_Static_assert(0x47080000u+CAPACITY==0x47c80000u,"stack reserve");
typedef struct {u32 offset, size, sum; u8 key[64];} file;
typedef struct {
    file files[SLOTS];
    u32 count,used,fill,token,serial,rx,tx,rd;
    u32 last_close,last_size,seq;
} state;
static state bank;
static u8 request[MAX_RPC], reply[MAX_RPC], wire[WIRE];
/* u32 is big endian in this target. No assumptions about wire alignment. */
static u32 get32(const u8 *p){
    return (u32)p[0]<<24|(u32)p[1]<<16|(u32)p[2]<<8|p[3];
}
static void put32(u8 *p,u32 v){
    p[0]=v>>24;p[1]=v>>16;p[2]=v>>8;p[3]=v;
}
static void cp(u8 *d,const u8 *s,u32 n){while(n--)*d++=*s++;}
static int same(const u8 *a,const u8 *b,u32 n){
    while(n--)if(*a++!=*b++)return 0;
    return 1;
}
static u32 length(const u8 *s){u32 n=0;while(s[n])n++;return n;}
static int eq(const u8 *d,u32 n,const char *s){
    return n==length((const u8*)s)+1 && same(d,(const u8*)s,n);
}
static u32 fail(u8 *a,const char *s){
    u32 n=length((const u8*)s)+1;a[0]=0;cp(a+1,(const u8*)s,n);return 1+n;
}
static const u32 crc_table[256] __attribute__((aligned(4)))={
#include "crc.inc"
};
static u32 update(u32 acc,const u8 *p,u32 n){
    while(n--)acc=crc_table[(acc^*p++)&255]^(acc>>8);
    return acc;
}
static u32 ack(u8 *a,u32 token,u32 n){
    a[0]=1;put32(a+1,token);put32(a+5,n);return 9;
}
/* Drop supplies "/transfers-YYMMDD/name". Explore supplies "/name".
 * Validate the parent separately before any read or write. */
static u32 keylen(const u8 **key,const u8 *p,u32 n){
    if(n<2||n>256||p[n-1])return 0;
    u32 pos=0;
    for(u32 i=0;i<n-1;i++){
        if(p[i]<32 || p[i]=='\\')return 0;
        if(p[i]=='/')pos=i+1;
    }
    *key=p+pos;u32 m=n-1-pos;
    if(!m||m>=64||(m==1&&p[pos]=='.')||(m==2&&p[pos]=='.'&&p[pos+1]=='.'))return 0;
    return m;
}
static u32 lookup(const u8 *key,u32 m){
    for(u32 i=0;i<SLOTS;i++)
        if(bank.files[i].size && same(bank.files[i].key,key,m+1))return i+1;
    return 0;
}
#include "relative.inc"
#include "persist.inc"
#include "device.inc"
#include "wtio.inc"
static u32 receive(u8 *a,const u8 *d,u32 n,u32 op){
    if(op==0x41 && n==8 && bank.last_close && get32(d)==bank.last_close &&
       get32(d+4)==bank.last_size)return ack(a,bank.last_close,bank.last_size);
    if(n<4||!bank.token||target_slot>=128||get32(d)!=bank.token)
        return fail(a,"No writer");
    file *f=&pending;
    u8 *p=STAGE109;
    if(op==0x41){
        if(n!=8||get32(d+4)!=f->size||bank.fill!=f->size)return fail(a,"Incomplete");
        /* Only CLOSE of a complete explicit USB import may provision its
         * destination. Neither OPEN, directory reads nor DELETE can do it. */
        if((sample_write && job!=MOUNT) || (!sample_write && cy.mode!=READY128)){
            if(!(sample_write?label_twin147():label_cycle147())){
                bank.token=0;return fail(a,"Bank activation failed");
            }
        }
        if(sample_write){
            if(target_slot>=SLOTS||!twin_active()||!commit109(target_slot,f->key,f->size,~bank.rx)){
                bank.token=0;return fail(a,"TWIN verify failed");
            }
            bank.last_close=bank.token;bank.last_size=f->size;bank.token=0;
            return ack(a,bank.last_close,f->size);
        }
        if(!save128()){bank.token=0;return fail(a,"CYCLE verify failed");}
        wt_reply=(u32)request[0]*256+request[1];
        __asm__ volatile("":::"memory");
        wt_job=1;return ~0u;
    }
    u32 h=op==0x46?16:12;
    if(n<=h||n-h>CHUNK||get32(d+4)!=n-h)return fail(a,"Length");
    u32 off=get32(d+8),num=n-h;
    if(off>bank.fill||num>f->size-off)return fail(a,"Offset");
    const u8 *src=d+h;
    if(h==16&&~update(0,src,num)!=get32(d+12))return fail(a,"Block CRC");
    if(off<bank.fill){
        if(num>bank.fill-off||!same(p+off,src,num))return fail(a,"Conflicting data");
    }else{
        cp(p+off,src,num);
        if(off<64&&off+num>=64){
            if(p[0]||p[1]||get32(p+4)!=f->size-64||get32(p+8)!=48000){
                bank.token=0;
                return fail(a,"Mono PCM16 48k only");
            }
        }
        bank.rx=update(bank.rx,src,num);
        bank.fill+=num;
    }
    ack(a,bank.token,num);put32(a+9,off);return 13;
}
static u32 file_ops(u8 *a,u32 op,const u8 *d,u32 n){
    if(op==0x20)return delete_sample(a,d,n);
    if(wt_job && op>=0x40)return fail(a,"DSP busy");
    if(op==0x05){
        a[0]=1;put32(a+1,0);put32(a+5,(128-wt_count)*262208);
        put32(a+9,0);put32(a+13,128*262208);
        return 17;
    }
    if(op==0x10)return listing(a,d,n);
    if(op==0x40)return start(a,d,n);
    if(op==0x41||op==0x42||op==0x46)return receive(a,d,n,op);
    if(op==0x22||op==0x30){
        const u8 *key=0;
        u32 m,dir=parse_file(&key,&m,d,n);
        if(!dir)return fail(a,"Bad path");
        if(op==0x22 && (dir==CYCLE_DIR || ((dir==ROOT_DIR||dir==DROP_DIR)&&is_tag(key,m)))){
            u32 ix=find_wave(key,m);
            if(ix && ix<=128)return ack(a,wt[ix-1].checksum,wt[ix-1].size);
        }
        /* Root read aliases for HW128 diagnostic clients only. */
        u32 i=dir==TWIN_DIR||dir==ROOT_DIR ? lookup(key,m):0;
        if(!i||!can_read())return fail(a,"Not found");
        const file *f=&bank.files[i-1];
        if(op==0x22)return ack(a,f->sum,f->size);
        bank.rd=i;return ack(a,i,f->size);
    }
    if(!bank.rd||n<4||bank.rd!=get32(d))return fail(a,"No reader");
    if(op==0x31){bank.rd=0;a[0]=1;return 1;}
    if(n!=12)return fail(a,"Length");
    const file *f=&bank.files[bank.rd-1];
    u32 m=get32(d+4),off=get32(d+8),h=op==0x36?17:13;
    if(!m||m>CHUNK||off>=f->size)return fail(a,"Range");
    if(m>f->size-off)m=f->size-off;
    ack(a,bank.rd,m);put32(a+9,off);
    const u8 *src=POOL+f->offset+off;
    if(op==0x36)put32(a+13,~update(0,src,m));
    cp(a+h,src,m);return h+m;
}

static const u8 caps[]={
    1,2,3,5,4,6,7,9,0x50,0x52,0x51,0x10,0x20,0x22,0x30,0x31,0x32,0x36,0x40,0x41,0x42,0x46,
    0x53,0x54,0x55,0x56,0x57,0x58,0x59,0x5a,0x5b,0x5c,0x5d,0x5e
};
static u32 unpack7(const u8 *p,u32 n){
    u32 j=0;
    while(n){
        u32 bits=*p++;n--;
        if(bits>=128||!n)return 0;
        u32 k=0;
        for(;k<7&&n;k++,n--){
            u32 x=*p++;
            if(x>=128||j>=MAX_RPC)return 0;
            request[j++]=x|((bits<<(k+1))&128);
        }
        if(k<7&&(bits&((1u<<(7-k))-1)))return 0;
    }
    return j;
}
static u32 transmit(u32 n){
    static const u8 hdr[]={0xf0,0,0x20,0x3c,0x10,0};
    if(n>MAX_RPC-5)return 0;
    u32 seq=++bank.seq;
    reply[0]=seq>>8;reply[1]=seq;reply[2]=request[0];reply[3]=request[1];reply[4]=request[4]|128;
    cp(wire,hdr,6);
    u32 i=0,z=6;
    while(i<n+5){
        u32 base=z++,bits=0;
        for(u32 k=0;k<7&&i<n+5;k++){
            u32 v=reply[i++];bits|=(v&128)>>(k+1);wire[z++]=v&127;
        }
        wire[base]=bits;
    }
    wire[z++]=0xf7;
    return USB_SEND(wire,z,0,2);
}
/* Receives only the 7-bit MIDI RPC body, at the tail of stock 0x4012092c.
 * A single route changes. All other operations use the original entry point. */
void twin_entry(const u8 *msg,u32 n,u32 port){
    if(n<6 || (port!=2&&port!=4))return;
    u32 op=msg[5];
    if((msg[0]&4u)||!(op==1||op==5||op==9||op==0x10||op==0x20||op==0x22||
        op==0x30||op==0x31||op==0x32||op==0x36||
        op==0x40||op==0x41||op==0x42||op==0x46||op==0x7c)){
        LEGACY(msg,n,port);return;
    }
    if(n>WIRE-7)return;
    u32 m=unpack7(msg,n);
    if(m<5||request[4]!=op)return;
    u8 *a=reply+5;const u8 *d=request+5;m-=5;
    u32 r;
    if(op==1 && !m){
        a[0]=0x2b;a[1]=sizeof(caps);
        cp(a+2,caps,sizeof(caps));
        cp(a+2+sizeof(caps),(const u8*)"Digitone II",12);
        r=14+sizeof(caps);
    }else if(op==9 && eq(d,m,"sample_file.interleaved_stereo_support")){
        a[0]=1;a[1]=0;r=2;
    }else if(op==9 && eq(d,m,"sample_file.mono_support")){
        a[0]=1;a[1]=1;r=2;
    }else if(op==9 && eq(d,m,"sample_file.sample_rates")){
        a[0]=4;cp(a+1,(const u8*)"48000",6);r=7;
    }else if(op==0x7c && port==2 && m>=8 && same(d,(const u8*)"TWIN109",7)){
        r=manage(a,d,m);
    }else if(op==0x7c&&port==2&&m>=8&&same(d,(const u8*)"CY128",5)){
        r=control128(a,d,m);
    }else if(op==1||op==9||op==0x7c){
        LEGACY(msg,n,port);return;
    }else if(port!=2 && (op==0x40||op==0x41||op==0x42||op==0x46||op==0x20)){
        r=fail(a,"Use USB Transfer");
    }else r=file_ops(a,op,d,m);
    if(r!=~0u)transmit(r);
}

static void flush_wt(void){
 if(cy.mode!=READY128){mount128();return;}
 if(wt_job==2){
  u32 n=finish_wt(reply+5);
  wt_job=0;transmit(n);
 }
}
#include "tdm.inc"
