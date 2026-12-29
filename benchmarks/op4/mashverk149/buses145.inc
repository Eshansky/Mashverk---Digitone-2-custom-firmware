static u32 seq136,age136;
static unsigned short peaks136[16];
static u32 signed136(u32 a,unsigned j){
    const u8 *p=(const u8 *)(a+2*j);
    return ((u32)p[0]<<8)|p[1];
}
static u32 held136[16],right136;
static unsigned input136[16];
static void refresh136(void){
    u32 stamp=X136->stamp;
    if(stamp!=seq136){
        seq136=stamp;age136=0;
        for(unsigned i=0;i<16;i++)peaks136[i]=X136->level[i];
    }else if(age136<32)++age136;
}
