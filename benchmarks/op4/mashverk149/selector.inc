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
        if(event[3]>=1&&event[3]<=8&&held98(view))return 1;
    }
    return ((int(*)(void *,const u32 *))0x40067470)(view,event);
}
