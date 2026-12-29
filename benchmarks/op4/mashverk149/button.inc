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
