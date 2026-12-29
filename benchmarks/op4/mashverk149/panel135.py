from pathlib import Path
base=Path(__file__).parent
def install(root):
 import cap144
 cap144.install(root)
 def edit(path,*pairs):
  file=root/path
  s=file.read_text()
  for old,new in pairs:
   assert old in s,old
   s=s.replace(old,new)
  file.write_text(s)
 edit('sampler/rec.c',('    if(type==18&&track', '''    if(type==19&&track<16&&KIT&&SOUND_TYPE(track)==19&&was!=19){
        *(volatile u8 *)(KIT+52+1163*track+86)=0;
        u32 owner=UI_OWNER();
        *(volatile u8 *)(KIT+52+1163*track+94)=0x39;
        *(volatile u8 *)(KIT+52+1163*track+95)=0x47;
        for(int j=0;owner&&j<3;j++){
            int id139=j==2?252:cyids[j];
            u32 ps=PARAM_SET(owner,id139,track);
            if(ps)SET_VALUE(ps,id139,j?(64<<8):(track?0:8<<8),track,0,0,1);
        }
    }
    if(type==18&&track'''))
 edit('sampler/fmt.c',('    native_id=0;', '    native_id=0;\n'+(base/'step135.inc').read_text()),
 ('t<=18)use','t<=19)use'),('    int n=t==6?48:', '    if(t==19)return DIAL;\n    int n=t==6?48:'),
 ('if(j==7||j==15){z+=dir;return (z<0?0:z>9?9:z)<<8;}','if(j==7||j==15)return value<0?0:value>2816?2816:value;'),
 ('''if(j==4||j==12){
                        int anim=s[SOUND_VALUES+2*(j==4?48:37)];
                        if(anim>=5){int h=(z>>3)+dir;return h<0?0:h>15?32512:(h*127+7)/15<<8;}
                    }''','if(j==4||j==12)return value<0?0:value>32512?32512:value;'))
 edit('waverider/page.c',('    SCREEN_DRAW(screen, canvas);','    extern u32 group138_view;group138_view=0;SCREEN_DRAW(screen, canvas);'),('if(t<0||t>18)return 0;', 'if(t==19)return 2;\n if(t<0||t>18)return 0;'),
 ('"LUP","RAND"','"LUP","RAND","S&H","WT2"'),('p=anim[n>9?9:n]','p=n>=11&&j==15?"WT1":anim[n>11?11:n]'),
 ('wr_active()==15?24:', 'wr_active()==16?2:wr_active()==15?24:'),('static const unsigned short cyids[24]', 'static const unsigned short buids139[2]={252,256};\nstatic const unsigned short cyids[24]'),('wr_active()==15?cyids:', 'wr_active()==16?buids139:wr_active()>=15?cyids:'),
 ('on>=2&&on<=15','on>=2&&on<=16'),('names_on<=15','names_on<=16'),
 ('    if(on>=3 && on<=15){','''    if(on==16){
        NAME_LONG(252)="Input Gain (dB)";NAME_LONG(256)="Stereo Width";
        NAME_SHORT(252)="GAIN";NAME_SHORT(256)="WID";
    }
    if(on>=3 && on<=15){'''),
 ('static void vstext(int kind,int j,int word,char *out){','''static void vstext(int kind,int j,int word,char *out){
 if(kind==16){
    int n=(word>>8)&127;
    if(j){wtext(2,n,out);return;}
    int db=n<64?-((64-n)*240+32)/64:((n-64)*120+31)/63;
    if(db){*out++=db<0?'-':'+';if(db<0)db=-db;}
    if(db>=100)*out++='0'+db/100;
    *out++='0'+db/10%10;
    if(db%10){*out++='.';*out++='0'+db%10;}
    *out=0;return;
 }'''),
 ('void wr_page_draw(void *view, void *canvas)\n{',(base/'group138.h').read_text()+(base/'bus135.inc').read_text()+'\nvoid wr_page_draw(void *view, void *canvas)\n{'),
 ('    if(kind>=2&&kind<=15){','''    if(kind==16){
        wr_names();bus135(view,canvas);
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
        return;
    }
    if(kind>=2&&kind<=15){'''))
