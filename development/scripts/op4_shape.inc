        if(page==5){
            static const char *const waves[]={"SIN","TRI","SAW","SQR","HALF","ABS","P25","P12","NOIS","PINK"};
            u8 *snd=KIT_POINTER+52+1163u*UI_TRACK;
            for(int i=0;i<8;i++){
                unsigned v=snd[21+2*opslots[i]]&127;
                if(i<4)texts[i]=waves[v>9?9:v];
                else{
                    char *p=buf[i]+8;
                    *p=0;
                    do{*--p='0'+v%10;v/=10;}while(v);
                    texts[i]=p;
                }
            }
        }else{
