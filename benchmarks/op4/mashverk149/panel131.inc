static void cycle131(void *view,void *c,int page){
    int v[10],fine=0;u8 lock[8]={0};char buf[8][10];
    for(int i=0;i<8;i++){
        int j=page*8+i,word=GET_VALUE(view,cyids[j],&lock[i])&65535;
        if(!i)fine=word;
        v[i]=(word>>8)&127;vstext(15,j,word,buf[i]);
    }
    cy_title134=0;cy_painted134=0;cy_moving134=0;
    v[8]=0;v[9]=0;
    if(page<2){
        if(v[7]>11)v[7]=11;
        if(v[7]==11){
            u8 tmp=0;
            v[8]=(GET_VALUE(view,cyids[11-8*page],&tmp)>>8)&127;
            v[9]=(GET_VALUE(view,cyids[10-8*page],&tmp)>>8)&127;
        }
        speed134(buf[4],v[4],v[7]);
        if(smp_knob_code==4 && FRAMES_NOW-smp_knob_at<1500u)cy_title134=1+v[3];
        plot134(c,page,v);
    }
    if(!cy_painted134)cy_watch134=0;
    extern int smp_func_held,smp_dsp_load(void),smp_skipped_any(void);
    for(int i=0;i<8;i++){
        int x=33+(i&3)*26,y=i<4?(page==2?27:46):0;
        int j=8*page+i;
        if(j==18){bitmap25(c,0x446452a8,77,34);continue;}
        const char *text=(page==2||i!=7)&&show25(i)?buf[i]:vs_short[2][j];
        if(smp_func_held&&i==3){
            int n=smp_dsp_load();char *p=buf[i];
            if(n<0)n=0;
            if(n>999)n=999;
            if(n>=100)*p++='0'+n/100;
            if(n>=10)*p++='0'+n/10%10;
            *p++='0'+n%10;*p++='%';*p=0;
            text=smp_skipped_any()?"SKIP":buf[i];
        }else if(page==2){
            if(!i){
                int pitch=v[0]+(v[0]>=96);
                if(pitch>=4 && pitch<=124)dr_icon(c,x,y+16,0,0,pitch);
                else{
                    /* Below the bottom of WaveTone's stock scale. */
                    int h=pitch<64?64-pitch:pitch-64;char low[4]={pitch<64?'-':'+','0'+h/10,'0'+h%10,0};
                    bitmap25(c,0x44646fd0,x-10,y+9);
                    label25(c,x,y+14,low);
                }
            }else if(i==1)dr_icon(c,x,y+16,0,15,v[i]);
            else if(i==3){int w=v[i]>>5;op_wave_icon(c,x,y+16,w<2?1-w:w);}
            else sub134(c,x,i&1,v[i]);
        }
        if(page==2){
            label25(c,x,y,text);
            if(lock[i])invert25(c,x,y,26);
        }else if(i<4){
            if(i==3&&smp_func_held)label25(c,x,44,text);
            else top134(c,i,x,i==3?buf[i]:text,v[i],show25(i),fine);
            if(lock[i])invert25(c,x,41,11);
        }else{
            if(i==7)glyph134(c,v[i]);
            else depth134(c,x,v[i],i==4,v[7]>=5);
            label25(c,x,0,text);
            if(lock[i])invert25(c,x,0,12);
        }
    }
}
