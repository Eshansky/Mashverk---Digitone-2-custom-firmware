/* List end at 1636. Slides use 1600..1611. The mask and values are copied
   into the appropriate voice/BUS when the event actually reaches the ISR. */
typedef struct { u32 mask,track; u16 value[8]; } Fx146;
static inline unsigned fxindex146(unsigned m,unsigned pos){
    static const u8 order[]={0,2,3,6,1,5,4,7};
    static const u8 pulse[]={10,12,11,15,14,0,0,8};
    if(!m)return pulse[pos];
    return m==8?order[pos]:pos;
}
static inline int top146(unsigned m,unsigned pos){
    if(!m)return pos==4?1:pos==7?7:pos<4?127:-1;
    if(m==1)return pos==0?126:pos==1?1:pos==3?127:-1;
    return m>8||m==5?-1:(int)limit100(m,pos);
}
static inline unsigned read146(const u16 *v,unsigned m,unsigned pos){
    if(!m)return (v[fxindex146(0,pos)]>>8)&127;
    if(m==1)return pos==1?((v[13]>>7)&1):pos==0?v[13]&127:(v[13]>>8)&127;
    return knob100(v,fxindex146(m,pos));
}
static void put146(u16 *v,unsigned m,unsigned pos,unsigned n){
    int top=top146(m,pos);
    if(top<0 || n>(unsigned)top)return;
    if(!m){v[fxindex146(0,pos)]=n<<8;return;}
    if(m==1){
        if(!pos)v[13]=(v[13]&0xff80)|n;
        else if(pos==1)v[13]=(v[13]&0xff7f)|(n<<7);
        else v[13]=(v[13]&0x80ff)|(n<<8);
        return;
    }
    unsigned lane=lane100(fxindex146(m,pos));
    v[lane]=(v[lane]&0xff00)|n;
}
static void apply146(u16 *v,const Fx146 *r){
    unsigned m=machine100(v[13]);
    for(unsigned i=0;i<8;i++)if((r->mask>>i)&1){
        unsigned raw=r->value[i];
        if((raw>>8)==m)put146(v,m,i,raw&255);
    }
}
