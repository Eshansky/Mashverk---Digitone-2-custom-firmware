static void grid138(void *c){
    TEXT(c,FONT,64,55,2,"BUS GROUP  T%d",group138_view);
    RECT(c,0,52,127,52,1);
    for(int i=0;i<16;i++){
        int x=5+15*(i&7),y=33-16*(i>>3);
        if(!(valid138&(1u<<i))){RECT(c,x+4,y+6,x+8,y+6,1);continue;}
        TEXT(c,DIGIT,x+6,y+4,2,"%d",i+1);
        if(draft138&(1u<<i))FILLED(c,x,y,x+12,y+12,-1);
        else if(shared139&(1u<<i)){
            for(int a=1;a<=11;a+=2){
                RECT(c,x+a,y,x+a,y,1);RECT(c,x+a,y+12,x+a,y+12,1);
                RECT(c,x,y+a,x,y+a,1);RECT(c,x+12,y+a,x+12,y+a,1);
            }
        }else OUTLINE(c,x,y,x+12,y+12,1);
    }
    if(notice139)TEXT(c,DIGIT,64,4,2,"ALSO IN BUS %d",notice139);
    else TEXT(c,DIGIT,64,4,2,draft138?"YES SAVE    NO BACK":"SELECT INPUTS");
}
