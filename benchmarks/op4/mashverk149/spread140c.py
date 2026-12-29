def install(t,edit):
 c=t/'mod22.c'
 edit(t/'pagehooks.S','    cmp.l   #38,%d0','''    cmp.l   #13,%d0
    bne.s  8f
    move.l #410,%d1
    move.l %d1,0x42432e4c
8:  cmp.l   #38,%d0''')
 edit(c,'id>320&&id!=331','id>320&&id!=410&&id!=331')
 edit(c,'void transport77(void){','''/* One independent spread update per free control packet. Never take
       two consecutive PERF slots. Prioritize stale state over refresh. */
static unsigned char spread140[16],sent140[16];
static unsigned scan140,turn140,changed140;
static inline unsigned next140(void){
    unsigned changed=changed140;
    if(!changed||((turn140++)&1))return 0;
    unsigned j=scan140;
    for(unsigned h=0;h<16;h++){
        j=(j+1)&15;
        if(changed&(1u<<j)){
            scan140=j;
            changed140&=~(1u<<j);
            sent140[j]=spread140[j];
            return (j==4?0x80:0x4000|((j>>1)<<9)|((j&1)<<7))|spread140[j];
        }
    }
    return 0;
}
void transport77(void){''')
 edit(c,'    if(bus){\n        u32 k=group77', '''    if(changed140){
        unsigned cmd=next140();
        if(cmd){*w=flags|cmd;return;}
    }
    if(bus){
        u32 k=group77''')
 edit(c,'        if(right136&(1u<<i))continue;', '''        u16 *lane=(u16 *)(FRAME+298+146*i);
        spread140[i]=0;
        if(right136&(1u<<i))continue;''')
 edit(c,'        if(a && ((const u8 *)a)[222]==6)', '''        /* Live and lock values use unsigned Q8.8 like PAN. Zero is reserved
           for empty/unassigned tracks. Center it before the link conversion. */
        if(a && *lane && *lane<=32512){
            int v143=(*lane>>8)-64;
            spread140[i]=(v143< -63?-63:v143)&127;
        }
        *lane=0;
        if(a && ((const u8 *)a)[222]==6)''')
 edit(c,'        *p=apply(a,slot,*p,', '''        if(slot==65){int p143=((int)(spread140[i]^64)-64)*256+((x->y*(v[7]-16384))>>14);
                      spread140[i]=(p143>16128?63:p143< -16128?-63:p143>>8)&127;goto pulse;}
        *p=apply(a,slot,*p,''')
 edit(c,'    perform77();bus_finish136();','''    perform77();bus_finish136();
    unsigned changes=0;
    for(unsigned i=0;i<16;i++)if(sent140[i]!=spread140[i])changes|=1u<<i;
    changed140=changes;''')
 st=t/'store.c'
 edit(st,'    u8 *bus139=(u8 *)live;', '''    u8 *bus139=(u8 *)live;
    /* Slot 65 uses lock ID 4 only in the pattern. In the sound the
       pre-existing packed envelope owns ID 4. Two tagged fractional
       bytes of binary switches carry spread independently. */
    bus139[150]=64;bus139[151]=0;
    if((s[199]&128)&&(s[239]==0xb2||s[239]==0xb3)){
        int q=s[199]&127;
        bus139[150]=s[239]==0xb3?(q?q:64):64+(q>>1);
        bus139[171]=bus139[177]=0;
    }''')
 edit(st,'    lfo4_saves++;','''    /* ID 0 used to be cleared by slot 65 before ins_pack. */
    s[28]=s[29]=0;
    unsigned depth=((const u8 *)live)[150];
    if(depth&&depth!=64&&depth<=127){s[199]=0x80|(depth&127);s[239]=0xb3;}
    else if((s[199]&128)&&(s[239]==0xb2||s[239]==0xb3))s[199]=s[239]=0;
    lfo4_saves++;''')
 # Cache only the last lookup, and only during this single audio callback.
 # Never cache the voice-local modulated temporary or a pointer across ticks.
 edit(c,'    refresh136();bus_prepare136();','''    refresh136();bus_prepare136();
    u32 previous140=0;
    u16 *row140=0;''')
 edit(c,'        u16 *v=a?ext_find(a):0;', '''        if(a!=previous140){row140=a?ext_find(a):0;previous140=a;}
        u16 *v=row140;''')
