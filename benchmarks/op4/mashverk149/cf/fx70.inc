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
static const struct {u32 len,cap,refs;char text[12];} tit0={4,4,0xffffffff,"Tape"};
static const struct {u32 len,cap,refs;char text[12];} tit1={7,7,0xffffffff,"Reverse"};
static const struct {u32 len,cap,refs;char text[12];} tit2={9,9,0xffffffff,"Disperser"};
static const struct {u32 len,cap,refs;char text[12];} tit3={8,8,0xffffffff,"Wavefold"};
static const struct {u32 len,cap,refs;char text[12];} tit4={8,8,0xffffffff,"Dub Echo"};
static const struct {u32 len,cap,refs;char text[12];} tit5={10,10,0xffffffff,"Compressor"};
const u32 record100[6][11]={{(u32)tit0.text,(u32)tit0.text,353,354,355,356,357,358,359,360,10},{(u32)tit1.text,(u32)tit1.text,361,362,363,364,365,366,367,368,10},{(u32)tit2.text,(u32)tit2.text,369,370,371,372,373,374,375,376,10},{(u32)tit3.text,(u32)tit3.text,377,378,379,380,381,382,383,384,10},{(u32)tit4.text,(u32)tit4.text,385,386,387,388,389,390,391,392,10},{(u32)tit5.text,(u32)tit5.text,402,404,405,408,403,407,406,409,10}};
static const char *const labels100[]={"WOW","FLUT","AGE","SAT","BUMP","WEAR","BIAS","MIX","TIME","FDBK","SPD","FADE","SYNC","REV","TONE","MIX","FRQ1","BW1","STG1","BLD1","FRQ2","BW2","STG2","MIX","FOLD","SYM","SOFT","TONE","HP","ENV","DEC","MIX","TIME","FDBK","HP","LP","SYNC","SAT","DUCK","MIX","THR","RAT","ATK","REL","SCF","RNG","GAIN","MIX"};
static const char *const division100[]={"1/128","1/64","1/32T","1/32","1/16T","1/16","1/8T","1/8","1/4T","1/8.","1/4","1/4."};
static const struct {u32 len,cap,refs;char text[11];} title97={10,10,0xffffffff,"Freq Shift"};
const u32 shift_record[11]={(u32)title97.text,(u32)title97.text,350,351,0,352,0,0,0,0,10};
extern void select97(u32,u32,u32);
static const struct {u32 len,cap,refs;char text[7];} title109={6,6,0xffffffff,"Bypass"};
static const u32 bypass109[11]={(u32)title109.text,(u32)title109.text,0,0,0,0,0,0,0,0,10};
static void *menu_view;
static u32 menu_sound,menu_type;
static u32 consumed97;
u32 shift_visible,shift_page;
static u32 state97(void *view,u32 snd){
    if(menu_view!=view || menu_sound!=snd)menu_view=0;
    if(!snd){shift_visible=0;return 0;}
    shift_visible=machine100(ext_get(snd,13));
    shift_page=(u32)(shift_visible==5?bypass109:shift_visible>=2?record100[shift_visible-(shift_visible>=6?3:2)]:shift_record);
    if(shift_visible)pulse_editor_view=0;
    return shift_visible;
}
static void clear97(void *view){
    for(int i=0;i<8;i++){
        u32 *timer=(u32 *)((Select)0x40113346)((u8 *)view+148,i);
        if(timer)*timer=0;
    }
    ((void(*)(void *))0x4011c7ba)(view);
}

/* Stock lookup uses 101 entries per audio track. Refuse a virtual ID
   before any held-step operation, including implicit creation of trigs. */
static int held98(void *view){
    volatile u32 *grid=(volatile u32 *)((u32 *)view)[27];
    return grid && ((volatile u8 *)grid)[616] && (grid[150]|grid[151]|grid[152]|grid[153]);
}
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

int eligible98(void *view,u32 id){
    if((id>=333 && id<=340)||(id>=350 && id<=392)||(id>=402 && id<=409))return 0;
    return ((int(*)(void *,u32))0x40064ccc)(view,id);
}
int turn98(void *view,const u32 *event){
    if(page69(view)==38){
        if(menu_view==view){
            u32 h=0,sound=pulse_target(view,&h);
            state97(view,sound);
            if(menu_view && event[3]==9 && event[4]){
                if((int)event[4]>0){if(menu_type<8)menu_type++;}else if(menu_type)menu_type--;
                ((void(*)(void *))0x4011c7ba)(view);
            }
            return 1;
        }
        if(event[3]>=1&&event[3]<=8&&held98(view)){edit146(view,event[3]-1,event);return 1;}
    }
    return ((int(*)(void *,const u32 *))0x40067470)(view,event);
}

u32 fx74_knob(void *view,u32 i){
    if(i<8 && page69(view)==38){
        u32 h=0,snd=pulse_target(view,&h);
        int menu=menu_view==view;
        int shift=state97(view,snd);
        if(menu || !snd)return 0;
        if(shift)return ((const u32 *)shift_page)[i+2];
    }
    if(pulse_editor_view==view && (i==4 || i==7)){
        u32 holder=0;
        if(page69(view)!=38)pulse_editor_view=0;
        else if(!editor73(view,pulse_target(view,&holder)))return 0;
    }
    return ((u32(*)(void *,u32))0x40063f24)(view,i);
}
int fx70_button(void *view,const u32 *event){
    u32 key=event[3],flags=event[4];
    if(key>=41 && key<=48){
        unsigned bit=1u<<(key-41);
        if(!(flags&1) && (consumed97&bit)){consumed97&=~bit;return 1;}
        if((flags&1) && !(flags&8))consumed97&=~bit;
        if(held98(view)&&page69(view)==38){
            if(flags&1)consumed97|=bit;
            if(!(flags&1))return 1;
        }
    }
    if(key>=10 && key<=15 && !(flags&1) && (consumed97&(1u<<key))){
        consumed97&=~(1u<<key);return 1;
    }
    if(key>=10 && key<=15 && (flags&1) && !(flags&8))consumed97&=~(1u<<key);
    if((flags&1)&&((key>=1 && key<=8)||key==16)){menu_view=0;shift_visible=0;}
    if((flags&1) && (key==10 || (key>=41 && key<=48) || key==11 || (key>=13 && key<=15))
        && page69(view)==38 && held98(view)){
        if(key>=41 && key<=48 && !(flags&8))edit146(view,key-41,0);
        if(key<16)consumed97|=1u<<key;
        return 1;
    }
    if(key>=10 && key<=15 && !(flags&2) && (flags&1) && page69(view)==38 &&
       !((int(*)(int))0x4011f7e4)(16) && !((int(*)(int))0x4011f7e4)(5)){
        u32 h=0,a=pulse_target(view,&h);
        int was_menu=menu_view==view;
        int is_shift=state97(view,a);
        if(was_menu && !menu_view){consumed97|=1u<<key;return 1;}
        if(a && !editor73(view,a) && (menu_view || key==13 || key==15 || (is_shift && key==10))){
            consumed97|=1u<<key;
            if((flags&8)&&(!menu_view||(key!=11&&key!=14)))return 1;
            if(!menu_view){
                menu_view=view;menu_sound=a;menu_type=is_shift==5?0:is_shift>=6?is_shift:is_shift+1;
            }else if(key==10){
                select97(a,h,menu_type>=6?menu_type:menu_type?menu_type-1:5);menu_view=0;state97(view,a);
            }else if(key==12)menu_view=0;
            else if(key==11||key==13){if(menu_type)menu_type--;}
            else if(menu_type<8)menu_type++;
            clear97(view);
            return 1;
        }
    }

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
