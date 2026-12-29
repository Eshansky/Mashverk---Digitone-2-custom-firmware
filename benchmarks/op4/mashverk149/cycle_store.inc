/* HW128. Two fixed extents, wholly inside the former sample pool.
 * The OS poller only reads on mount. Writes occur in the USB worker, only
 * on a validated USB close. Inspecting and polling only read the volume. No caller-supplied LBA. */
enum { OLDROOT=0x600000, IMAGE=OLDROOT+1, A128=0x6a0000, B128=0x6b2000,
       WT_SLOTS=128, DATA_OFF=1+WT_SLOTS, PAY=513,
       EXT=DATA_OFF+WT_SLOTS*PAY, CHECKS=(EXT+127)/128,
       WT_MAGIC=0x43593138u, WT_HEAD=0x57483138u, WT_REMOVED=0x57443130u,
       WAIT128=0, OFF128=1, VERIFY128, CLEAN128, HEAD128, LOAD128, READY128, BLOCK128 };
_Static_assert(A128>IMAGE+128*2048 && A128+EXT<B128 && B128+EXT<IMAGE+400*2048,"legacy tail");
_Static_assert(EXT==65793 && (262208+511)/512==PAY && CHECKS==515,"geometry");
typedef struct {
 u8 buf[65536],heads[2][65536],tmp[512];
 volatile u32 mode;
 u32 identity,checked,marks,scan,slot,side,offset,hash,bad,recovered,reason;
 u32 seq[128]; u8 live[128],damaged[128];
} cycle_volume;
static cycle_volume cy __attribute__((section(".wtstate"),aligned(32)));
static u32 root128(u32 b){return b?B128:A128;}
static int valid128(u32 b,u32 ix,u32 n){
 return geom()&&b<2&&n&&n<=128&&ix<EXT&&n<=EXT-ix;
}
static int read128(u32 b,u32 ix,u32 n){
 return valid128(b,ix,n)&&!MMC_READ(root128(b)+ix,n*512,cy.buf);
}
static int write128(u32 b,u32 ix,u32 n){
 if(!valid128(b,ix,n))return 0;
 if(ix==0){
  if(n!=1||cy.mode!=CLEAN128||cy.checked!=CHECKS*2)return 0;
 }else{
  if(cy.mode!=READY128||cy.marks!=3||target_slot>=128||cy.damaged[target_slot])return 0;
  u32 base=DATA_OFF+target_slot*PAY;
  if(cy.live[target_slot]==b+1)return 0;
  if(ix!=1+target_slot||n!=1){
   if(ix<base||ix+n>base+PAY)return 0;
  }
 }
 return !MMC_WRITE(root128(b)+ix,n*512,cy.buf);
}
static u32 crc128(const u8 *s,u32 n){return ~update(~0u,s,n);}
static int deny128(u32 reason){cy.reason=reason;cy.mode=BLOCK128;return 0;}
/* The old DN2Q high water mark must actually end before our first sector.
 * The HW126 zero-page count alone is not evidence of this. */
static int legacy128(void){
 u8 *p=cy.buf;
 if(!geom()||MMC_READ(OLDROOT,512,p))return deny128(1);
 u32 magic=get32(p),n=get32(p+8),dir=get32(p+12),fp=crc128(p,512);
 /* Native: an unused header AND empty catalogue. Use a separate identity,
    never create an artificial DN2Q directory. Unexpected bytes fail closed. */
 if(!magic && zeroes(p,512)){
  if(MMC_READ(IMAGE,4096,p)||!zeroes(p,4096))return deny128(3);
  fp=0x4d563031u; /* MV01 */
  if(cy.identity && cy.identity!=fp)return deny128(4);
  cy.identity=fp;return 1;
 }
 if(magic!=0x444e3251u||get32(p+16)!=(~magic^n^dir)||n<4096||n>(A128-IMAGE)*512u)return deny128(2);
 if(MMC_READ(IMAGE,4096,p)||get32(p)!=0x534d5031)return deny128(3);
 u32 a=1,b=0;
 for(u32 k=0;k<4096;k++){a+=p[k];b+=a;}
 if(((b<<16)^a)!=dir||(cy.identity&&fp!=cy.identity)||!fp)return deny128(4);
 cy.identity=fp;return 1;
}
static void clear128(u8 *p,u32 n){while(n--)*p++=0;}
static void seal128(u8 *p){put32(p+508,crc128(p,508));}
static void label128(u32 b){
 u8 *p=cy.tmp;clear128(p,512);
 put32(p,WT_MAGIC);put32(p+4,1);put32(p+8,root128(b));put32(p+12,EXT);
 put32(p+16,cy.identity);put32(p+20,EXPECT);put32(p+24,PAY);seal128(p);
}
static int inspect128(void){
 if(!legacy128())return 0;
 u32 mask=0;
 for(u32 b=0;b<2;b++){
  if(!read128(b,0,1))return deny128(5);
  if(zeroes(cy.buf,512))continue;
  label128(b);
  if(!same(cy.buf,cy.tmp,512))return deny128(6);
  mask|=1u<<b;
 }
 cy.marks=mask;return 1;
}
static int check_next128(u32 step){
 if(cy.mode!=VERIFY128||step!=cy.checked||step>=2*CHECKS)return 0;
 u32 b=step>=CHECKS,ix=(step-b*CHECKS)*128,n=EXT-ix;
 if(n>128)n=128;
 if(!read128(b,ix,n))return deny128(7);
 if(!ix&&(cy.marks&(1u<<b))){
  label128(b);
  if(!same(cy.buf,cy.tmp,512))return deny128(8);
  clear128(cy.buf,512);
 }
 if(!zeroes(cy.buf,n*512))return deny128(9);
 if(++cy.checked==2*CHECKS)cy.mode=CLEAN128;
 return 1;
}
static int enable128(void){
 u32 before=cy.marks;
 if(cy.mode!=CLEAN128||cy.checked!=2*CHECKS||!inspect128())return 0;
 if(before!=cy.marks || before==3)return deny128(8);
 for(u32 b=0;b<2;b++)if(!(cy.marks&(1u<<b))){
  if(!read128(b,0,1)||!zeroes(cy.buf,512))return deny128(8);
  label128(b);cp(cy.buf,cy.tmp,512);
  if(!write128(b,0,1)||!read128(b,0,1)||!same(cy.buf,cy.tmp,512))return deny128(10);
 }
 cy.marks=3;cy.mode=READY128;
 return 1;
}
/* USB-only. Returning status does not perform any I/O. */
static u32 control128(u8 *a,const u8 *d,u32 n){
 int pattern=n==8&&same(d,(const u8*)"CY128PTN",8);
 if(pattern||(n==8&&same(d,(const u8*)"CY128KIT",8))){
  /* Snapshot only. Querying the kit never changes the load order. */
  u32 base[6],all[6],ready[6];selection133(base,all);
  const u32 *mask=pattern?all:base;
  a[0]=1;cp(a+1,(const u8*)(pattern?"CY133PTN":"CY132KIT"),8);
  for(u32 i=0;i<6;i++){
   ready[i]=0;
   if(mask[i])for(u32 j=0;j<32;j++)if(mask[i]&(1u<<j)){
    u32 k=32*i+j;
    if(k<64 ? ready109[k] : wt[k-64].size)ready[i]|=1u<<j;
   }
   if(pattern)put32(a+57+4*i,base[i]);
   put32(a+9+4*i,mask[i]);put32(a+33+4*i,ready[i]);
  }
  return pattern?81:57;
 }
 if(n==8&&same(d,(const u8*)"CY128GET",8)){
 }else return fail(a,"Invalid");
 a[0]=1;cp(a+1,(const u8*)"CY128OK!",8);
 put32(a+9,cy.mode);put32(a+13,cy.checked);put32(a+17,2*CHECKS);
 put32(a+21,cy.slot);put32(a+25,wt_count);put32(a+29,cy.reason);
 put32(a+33,cy.bad);put32(a+37,cy.recovered);put32(a+41,cy.marks);
 put32(a+45,SECTORS);put32(a+49,cy.identity);return 53;
}
static u8 *head128(u32 b,u32 k){return cy.heads[b]+k*512;}
static u32 validhead128(u32 b,u32 k){
 u8 *p=head128(b,k),*key=p+24;u32 size=get32(p+12);
 if(get32(p+4)!=k+128*b||get32(p+20)!=cy.identity||
    get32(p+508)!=crc128(p,508))return 0;
 if(get32(p)==WT_REMOVED)
  return !size&&!get32(p+16)&&zeroes(key,508-24)?get32(p+8):0;
 if(get32(p)!=WT_HEAD||size<4160||size>262208||(size-64)%4096)return 0;
 u32 i=0;
 while(i<64&&key[i]){if(key[i]<32||key[i]=='/'||key[i]=='\\')return 0;i++;}
 if(i==64||i<13||key[0]!='W'||key[1]!='T'||key[5]!='-'||key[11]!='-'||
    number(key+2,3)!=k+1||number(key+6,5)<10000)return 0;
 return get32(p+8);
}
static int payload128(u32 k,u32 b,u32 size,u32 sum){
 u32 base=DATA_OFF+k*PAY,acc128=~0u;
 for(u32 off=0;off<size;off+=65536){
  u32 len=size-off;if(len>65536)len=65536;
  u32 n=(len+511)>>9,ix=base+(off>>9);
  cp(cy.buf,STAGE109+off,len);clear128(cy.buf+len,n*512-len);
  if(!write128(b,ix,n)||!read128(b,ix,n)||!same(cy.buf,STAGE109+off,len))return 0;
  acc128=update(acc128,cy.buf,len);
 }
 return ~acc128==sum;
}
/* Only explicitly addressed USB CLOSE or DELETE can commit a header.
 * Revalidate the volume and both on-disk generations before each pass.
 * A deletion rotates two checksummed tombstones, one sector at a time.
 * A failed second pass leaves the first verified tombstone in place. */
static int commit128(u32 remove){
 u32 k=target_slot,n=remove?0:pending.size,sum=remove?0:~bank.rx;
 if(cy.mode!=READY128||k>=128||cy.damaged[k]||cy.seq[k]==~0u)return 0;
 if(remove){
  if(!wt[k].size||!cy.live[k]||!cy.seq[k])return 0;
 }else if(n<4160||n>262208||(n-64)%4096)return 0;
 if(!inspect128()||cy.marks!=3)return deny128(11);
 for(u32 i=0;i<2;i++)
  if(!read128(i,1+k,1)||!same(head128(i,k),cy.buf,512))return deny128(12);
 u32 b=cy.live[k]==1?1:0,g=cy.seq[k]+1;
 if(!remove&&!payload128(k,b,n,sum))return deny128(13);
 u8 *p=cy.tmp;clear128(p,512);
 put32(p,remove?WT_REMOVED:WT_HEAD);put32(p+4,k+128*b);put32(p+8,g);
 put32(p+12,n);put32(p+16,sum);put32(p+20,cy.identity);
 if(!remove)cp(p+24,pending.key,length(pending.key)+1);
 seal128(p);
 cp(cy.buf,p,512);
 if(!write128(b,1+k,1)||!read128(b,1+k,1)||!same(cy.buf,p,512))return deny128(14);
 cp(head128(b,k),p,512);cy.seq[k]=g;cy.live[k]=b+1;
 return 1;
}
static int save128(void){return commit128(0);}
/* Split the existing staging area into two 256 KiB PCM pages. The 64-byte
   header is checked in the read buffer and included in the disk CRC. */
enum { PAGE132=262144 };
_Static_assert(2*PAGE132==0x47080000-0x47000000,"two PCM pages");
static int priority_active132(void){
    return cy.mode==WAIT128||cy.mode==HEAD128||cy.mode==LOAD128;
}
static int defer_twin132(int tier){
    return priority_active132() && !q132.skip_early && !q132.fail &&
        (q132.staged || cy.offset || pick132(2,6,tier)<128);
}
static void send132(void){
    if(wt_job || !q132.staged)return;
    u32 k=cy.slot;
    u8 *h=head128(cy.side,k);
    target_slot=k;
    pending.size=get32(h+12);
    pending.sum=~cy.hash;
    pending.offset=PAGE132*q132.side;
    cp(pending.key,h+24,64);
    wt_gain=number(pending.key+6,5);
    seen132(64+k);
    q132.side^=1;cy.offset=0;q132.staged=0;
    __asm__ volatile("":::"memory");
    wt_job=1;
}
static void mount128(void){
 if(cy.mode==WAIT128){
  if(!READY||job==UNKNOWN||q132.read_twin)return;
  if(phase==LOADING && !defer_twin132(HOT133))return;
  if(q132.skip_early&&(dirty109[0]||dirty109[1]))return;
  if(!inspect128())return;
  if(cy.marks!=3 && (phase==LOADING||dirty109[0]||dirty109[1])){
   q132.skip_early=1;return;
  }
  cy.mode=cy.marks==3?HEAD128:OFF128;
  return;
 }
 if(cy.mode==HEAD128){
  if(q132.read_twin)return;
  if(!read128(cy.scan,1,128)){deny128(15);return;}
  cp(cy.heads[cy.scan],cy.buf,65536);
  if(++cy.scan==2)cy.mode=LOAD128;
  return;
 }
 if(cy.mode!=LOAD128)return;
 if(wt_job==2){
  wt_record *r=wt+target_slot;
  preview131(target_slot,pending.size,STAGE109+pending.offset);
  r->checksum=pending.sum;cp(r->name,pending.key,64);
  __asm__ volatile("":::"memory");
  r->size=pending.size;wt_used+=pending.size;wt_count++;
  shown109++;wt_job=0;
 }
 if(q132.fail){if(!wt_job)deny128(16);return;}
 if(q132.staged){send132();if(q132.staged)return;}
 if(q132.read_twin)return;
 for(;;){
  if(!cy.offset){
   u32 k=pick132(2,6,BASE133);
   if(k>=128)k=pick132(2,6,HOT133);
   if(k>=128){
    if(phase==LOADING)return;
    k=pick132(2,6,0);
    if(k>=128){
     if(!wt_job && !dirty109[0] && !dirty109[1]){cy.slot=128;cy.mode=READY128;}
     return;
    }
   }
   cy.slot=k;
   u32 a=validhead128(0,k),b=validhead128(1,k);
   if(!a&&!b){
    if(!zeroes(head128(0,k),512)||!zeroes(head128(1,k),512)){
     cy.bad++;cy.damaged[k]=1;
    }
    seen132(64+k);continue;
   }
   cy.side=b>a;cy.seq[k]=b>a?b:a;
   if((!a&&!zeroes(head128(0,k),512))||(!b&&!zeroes(head128(1,k),512)))cy.recovered++;
   if(get32(head128(cy.side,k))==WT_REMOVED){
    cy.live[k]=cy.side+1;seen132(64+k);continue;
   }
   cy.hash=~0u;q132.invalid=0;
  }
  u32 k=cy.slot;
  u8 *h=head128(cy.side,k);u32 size=get32(h+12),len=size-cy.offset;
  if(len>65536)len=65536;
  if(!read128(cy.side,DATA_OFF+k*PAY+(cy.offset>>9),(len+511)>>9)){
   q132.fail=1;if(!wt_job)deny128(16);return;
  }
  u8 *to=STAGE109+q132.side*PAGE132;
  if(!cy.offset){
   q132.invalid=cy.buf[0]||cy.buf[1]||get32(cy.buf+4)!=size-64||get32(cy.buf+8)!=48000;
   cy.hash=copy_crc133(update(cy.hash,cy.buf,64),to,cy.buf+64,len-64);
  }else if(cy.offset==PAGE132){
   if(len!=64){q132.fail=1;return;}
   cy.hash=copy_crc133(cy.hash,(u8 *)q132.tail[q132.side],cy.buf,64);
  }else cy.hash=copy_crc133(cy.hash,to+(cy.offset-64),cy.buf,len);
  cy.offset+=len;
  if(cy.offset<size)return;
  if(~cy.hash!=get32(h+16)||q132.invalid){
   u32 other=cy.side^1,gen=validhead128(other,k);
   if(gen&&gen<get32(h+8)){
    clear128(h,512);cy.recovered++;cy.offset=0;cy.damaged[k]=1;return;
   }
   cy.damaged[k]=1;cy.bad++;cy.offset=0;seen132(64+k);return;
  }
  cy.live[k]=cy.side+1;
  q132.staged=1;send132();return;
 }
}
