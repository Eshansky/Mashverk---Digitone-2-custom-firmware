static unsigned view146(void *view,u32 m,u16 *values){
    if(!held98(view) || menu_view || pulse_editor_view==view)return 0;
    return FXGRID146(((void **)view)[27],m,values,-1,0,0,0);
}
static u32 preview146(void *view,unsigned m,u16 *v){
    u16 data[8];
    u32 mask=view146(view,m,data);
    for(unsigned i=0;i<8;i++)if((mask>>i)&1)put146(v,m,i,data[i]);
    return mask;
}
static void edit146(void *view,unsigned pos,const u32 *ev){
    if(menu_view||pos>7||pulse_editor_view==view)return;
    u32 holder=0,sound=pulse_target(view,&holder);
    if(!sound||((u8*)sound)[222]==4)return;
    unsigned m=state97(view,sound);
    int top=top146(m,pos);
    if(top<0)return;
    const u16 *v=ext_find(sound);
    if(!v)v=ext_default;
    int base=read146(v,m,pos),delta=0;
    void *focus=(u8*)view+148;
    if(ev){
        /* Run the same descriptor, push scaling and timer as a free turn.
           Do not pass an insert ID to the OS's 101-slot pattern methods. */
        unsigned id=(m?((const u32*)shift_page):pulse_record)[pos+2];
        if(!id)return;
        const u32 *r=(const u32*)((u32(*)(u32))0x400c2418u)(id);
        if(!r||!r[4])return;
        int push=((const u8*)ev)[20];
        int d=(int)ev[4]*(int)r[push?2:1];
        u32 args[7];for(int j=0;j<7;j++)args[j]=((const u32*)r[4])[j];
        int step=((int(*)(void*,u32,int,u32*,int))0x4011336eu)(focus,pos,d,args,push);
        if(!step)return;
        delta=step>0?(step+255)>>8:-((-step+255)>>8);
    }
    int result=FXGRID146(((void**)view)[27],m,0,pos,base,delta,top);
    if(result<0)((void(*)(void*,const char*))0x400562e6u)(((void**)view)[27],"LOCKS FULL");
    if(result>=0){
        u32 *timer=(u32*)((Select)0x40113346)(focus,pos);
        if(timer)*timer=ev?18:0;
    }
    ((void(*)(void*))0x4011c7ba)(view);
}
