def install(root):
 def change(path,*pairs):
  a=root/path;s=a.read_text()
  for old,new in pairs:
   assert old in s,(a,old)
   s=s.replace(old,new)
  a.write_text(s)
 change('sampler/rec.c',('    if((type==16||type==17)', '''    if((type==20||type==21)&&track<16&&KIT&&SOUND_TYPE(track)==(int)type&&was!=(int)type){
        u32 owner=UI_OWNER();
        static const u8 fresh[2][8]={{64,52,115,74,95,57,96,105},{64,0,16,0,64,32,16,102}};
        for(int j=0;owner&&j<8;j++){
            u32 ps=PARAM_SET(owner,drids[j],track);
            if(ps)SET_VALUE(ps,drids[j],(u32)fresh[type-20][j]<<8,track,0,0,1);
        }
    }
    if((type==16||type==17)'''))
 change('sampler/fmt.c',('t<=19)use','t<=21)use'),('if(t==18)return j==0','if(t==20||t==21)return !j?TUNING:t==21&&j!=7?CHOICE:DIAL;\n        if(t==18)return j==0'),
 ('t==18?24:t==17','t>=20?8:t==18?24:t==17'),
 ('s[SOUND_TYPE]==18) && slot','s[SOUND_TYPE]==18||s[SOUND_TYPE]==20||s[SOUND_TYPE]==21) && slot'),
 ('s[SOUND_TYPE]==17?18:16','s[SOUND_TYPE]>=20?8:s[SOUND_TYPE]==17?18:16'),
 ('                if(s[SOUND_TYPE]>=16 && j && !twin){','''                if(s[SOUND_TYPE]==21 && j>=1 && j<=6){
                    int bit=(j==1||j==2||j==6)?12:13;
                    int step=(old>>bit)+dir,max=32767>>bit;
                    return step<0?0:(step>max?max:step)<<bit;
                }
                if(s[SOUND_TYPE]>=20 && j && smp_func_held){
                    if(j==7||j<=3)return snap_level(dir)<<8;
                    return snap_dial(old>>8,dir)<<8;
                }
                if(s[SOUND_TYPE]>=16 && j && !twin){'''))
 change('waverider/page.c',('if(t==19)return 2;','if(t==20||t==21)return 4;\n if(t==19)return 2;'),
 ('wr_active()==16?2:', 'wr_active()>=17?8:wr_active()==16?2:'),('wr_active()>=15?cyids:', 'wr_active()==15?cyids:'),
 ('on<=16)', 'on<=18)'),
 ('static void vstext(','''static const char *const panel142[2][8]={
 {"TUN","16'","8'","4'","BRI","SPD","ENS","LEV"},
 {"TUN","DIV1","DIV2","OP","WAV1","WAV2","SHFT","LEV"}};
static const char *const help142[2][8]={
 {"Tune","16' Register","8' Register","4' Register","Brightness","Ensemble Speed","Ensemble","Level"},
 {"Tune","Divider 1","Divider 2","Logic Operation","Waveform 1","Waveform 2","Bit Rotation","Level"}};
static void vstext('''),
 (' if(kind==15){\n    if(j==8||j==16)', ''' if(kind==17||kind==18){
    if(kind==17||j==7){wtext(2,n,out);return;}
    if(j<=2||j==6){wtext(2,(n>>4)+(j!=6),out);return;}
    static const char *const choices[]={"XOR","AND","OR","NAND","SIN","TRI","SAW","SQR"};
    const char *p=choices[(j==3?0:4)+(n>>5)];while((*out++=*p++)){}return;
 }
 if(kind==15){
    if(j==8||j==16)'''),
 ('    if(on==16){','''    if(on==17||on==18){
        for(int j=0;j<8;j++){
            NAME_LONG(drids[j])=help142[on-17][j];NAME_SHORT(drids[j])=panel142[on-17][j];
        }
    }
    if(on==16){'''),
 ('void wr_page_draw(void *view, void *canvas)', '''static void draw142(void *view,void *c,int kind){
    for(int j=0;j<8;j++){
        u8 lock=0;
        int word=GET_VALUE(view,drids[j],&lock)&65535,v=(word>>8)&127;
        int x=33+26*(j&3),base=j<4?27:0,y=base+16;
        char text[12];vstext(kind,j,word,text);
        label25(c,x,base,show25(j)?text:panel142[kind-17][j]);
        if(!j)dr_icon(c,x,y,0,0,v);
        else if(j==7||(kind==17&&j<=3))dr_icon(c,x,y,0,15,v);
        else if(kind==17&&j==4)dial25(c,x-9,base+7,v,0);
        else if(kind==17){
            static const signed char sine[16]={0,2,4,5,5,5,4,2,0,-2,-4,-5,-5,-5,-4,-2};
            for(int k=0;k<(j==5?1:3);k++){
                int last=y;
                for(int i=0;i<=18;i++){
                    int ph=j==5?(i*(64+v)>>6):i+(k-1)*(v*6/127);
                    int h=y+(j==5?sine[ph&15]:sine[ph&15]/2+(k-1)*(2+v/42));
                    if(i)op_line(c,x+i-10,last,x+i-9,h);
                    last=h;
                }
            }
            if(j==5){op_line(c,x-9,y-7,x+9,y-7);column(c,x-9+18*v/127,y-8,y-6);}
        }else if(j==4||j==5)op_wave_icon(c,x,y,v>>5);
        else if(j==6){
            for(int k=0;k<8;k++){
                int l=x-8+k*2,h=y+(((0xb2>>((k-(v>>4))&7))&1)?4:-3);
                column(c,l,y-6,h);if(k==(v>>4))px(c,l,y+7);
            }
        }else{
            int w=j==3?11:8;
            column(c,x-w,y-7,y+7);column(c,x+w,y-7,y+7);
            op_line(c,x-w,y-7,x+w,y-7);op_line(c,x-w,y+7,x+w,y+7);
            label25(c,x,y-3,text);
        }
        if(lock)invert25(c,x,base,26);
    }
}
void wr_page_draw(void *view, void *canvas)'''),
 ('    if(kind==3){\n        wr_names();','''    if(kind==17||kind==18){
        wr_names();draw142(view,canvas,kind);
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);return;
    }
    if(kind==3){
        wr_names();'''))
