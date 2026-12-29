/* Plain YES enters the pattern editor. Only that editor owns the arrows.
   Never store a menu flag in a sound or in its serialized step words. */
extern void pulse_enable(u32 sound,u32 holder,u32 on);
extern void pulse_rotate(u32 sound,u32 holder,int right);
void *pulse_editor_view;
static u32 pulse_editor_sound;
static void *pulse_closing;
static u32 editor73(void *view,u32 sound){
    if(view!=pulse_editor_view || sound!=pulse_editor_sound)pulse_editor_view=0;
    return pulse_editor_view!=0;
}
static u32 pulse_target(void *view,u32 *holder){
    u32 *vt=*(u32 **)view;
    /* Same virtual as the knob setter: LVL, current track. */
    u32 *ps=((u32 *(*)(void *,u32,u32))vt[196/4])(view,338,0xffffffffu);
    if(!ps || !ps[4])return 0;
    *holder=ps[4];
    u32 *ops=*(u32 **)*holder;
    if(!ops || !ops[10])return 0;
    return ((u32 (*)(u32))ops[10])(*holder);
}
/* A track change may arrive before the first repaint. Do not write to the
   new track through an encoder whose meaning has just changed. */
u32 fx74_knob(void *view,u32 i){
    if(pulse_editor_view==view && (i==4 || i==7)){
        u32 holder=0;
        if(page69(view)!=38)pulse_editor_view=0;
        else if(!editor73(view,pulse_target(view,&holder)))return 0;
    }
    return ((u32(*)(void *,u32))0x40063f24)(view,i);
}
int fx70_button(void *view,const u32 *event){
    u32 key=event[3],flags=event[4];
    /* Consume the matching NO release, even though the editor is closed. */
    if(key==12 && pulse_closing==view){
        if(!(flags&1)){pulse_closing=0;return 1;}
        if(flags&8)return 1;
        pulse_closing=0;
    }
    if(pulse_editor_view==view && (flags&1) && ((key>=1 && key<=8) || key==16)){
        pulse_editor_view=0;
        ((void(*)(void *))0x4011c7ba)(view);
    }
    if(key<10 || key>15)goto stock;
    int rotate=(flags&2) && (key==13 || key==15);
    if((flags&2) && !rotate)goto stock;
    if(page69(view)!=38){pulse_editor_view=0;goto stock;}
    if(key!=10 && !pulse_editor_view)goto stock;
    if(((int(*)(int))0x4011f7e4)(16) || ((int(*)(int))0x4011f7e4)(5))goto stock;
    u32 holder=0,snd=pulse_target(view,&holder);
    if(!snd){pulse_editor_view=0;goto stock;}
    u32 editing=editor73(view,snd);
    if(key!=10 && !editing)goto stock;
    if(!(flags&1))return 1;
    if(key==10 || key==12){
        if(flags&8)return 1;
        pulse_editor_view=key==10?view:0;
        pulse_editor_sound=snd;
        pulse_closing=key==12?view:0;
        /* E and H have changed meaning. Clear their old value displays. */
        for(int i=4;i<=7;i+=3){
            u32 *timer=(u32 *)((Select)0x40113346)((u8 *)view+148,i);
            if(timer)*timer=0;
        }
    }else if(rotate){
        pulse_rotate(snd,holder,key==15);
    }else{
        u32 n=pulse_len(snd),k=pulse_cursor<n?pulse_cursor:n-1;
        if(key==13)k=k?k-1:n-1;
        if(key==15)k=k+1<n?k+1:0;
        pulse_cursor=k;
        if(key==11 || key==14)pulse_enable(snd,holder,key==11);
    }
    ((void(*)(void *))0x4011c7ba)(view);
    return 1;
stock:
    return ((int(*)(void *,const u32 *))0x4006787c)(view,event);
}
