from pathlib import Path
init=[[64,36,48,22,0,42,84,127,64,64,64,64,110,110,100,102],[64,51,72,32,64,64,0,106,127,63,44,25,22,12,8,4]]
def patch(root):
 def change(path,*pairs):
  f=root/path;s=f.read_text()
  for a,b in pairs:
   assert a in s,a
   s=s.replace(a,b)
  f.write_text(s)
 change('sampler/rec.c',('    if(type==15 && track', '''    if((type==16||type==17)&&track<16&&KIT&&SOUND_TYPE(track)==(int)type&&was!=(int)type){
        u32 owner=UI_OWNER();
        static const u8 vi[2][16]='''+str(init).replace('[','{').replace(']','}')+''';
        for(int j=0;owner&&j<16;j++){
            u32 ps=PARAM_SET(owner,drids[j],track);
            if(ps)SET_VALUE(ps,drids[j],(u32)vi[type-16][j]<<8,track,0,0,1);
        }
    }
    if(type==15 && track'''))
 change('sampler/fmt.c',('if(t==15)return j', 'if(t==16||t==17)return j?DIAL:TUNING;\n        if(t==15)return j'),('t<=15)use','t<=17)use'),('||s[SOUND_TYPE]==15) && slot','||s[SOUND_TYPE]==15||s[SOUND_TYPE]==16||s[SOUND_TYPE]==17) && slot'),('                if(twin && j!=0', '''                if(s[SOUND_TYPE]>=16 && j){
                    int x=old>>8;
                    if(smp_func_held){
                        if(s[SOUND_TYPE]==16 && j>=4&&j<=7)
                            return (dir>0?(x<42?42:x<84?84:127):(x>84?84:x>42?42:0))<<8;
                        if((s[SOUND_TYPE]==16&&j>=12)||(s[SOUND_TYPE]==17&&j>=7))return dir>0?25600:0;
                        return (dir>0?(x<64?64:127):(x>64?64:0))<<8;
                    }
                    int step=native_turn(id);
                    x+=step?step:dir;
                    return x<0?0:x>127?32512:x<<8;
                }
                if(twin && j!=0'''))
 change('waverider/page.c',('t>15)return 0;', 't>17)return 0;'),('on<=12','on<=14'),('kind<=12','kind<=14'),('static void op_header(int j,int word,char *dst){','''static const char *const vs_short[2][16]={
 {"TUN","X","Y","DET","W.A","W.B","W.C","W.D","INTA","INTB","INTC","INTD","LV.A","LV.B","LV.C","LV.D"},
 {"TUN","CTR","WID","AMT","ODD","TLT","INH","LEV","H1","H2","H3","H4","H5","H6","H7","H8"}};
static const char *const vs_long[2][16]={
 {"Tune","Vector X","Vector Y","Detune","Wave A","Wave B","Wave C","Wave D","Interval A","Interval B","Interval C","Interval D","Level A","Level B","Level C","Level D"},
 {"Tune","Spectral Center","Bandwidth","Focus Amount","Odd Even Balance","Spectral Tilt","Inharmonicity","Level","Fundamental","Harmonic 2","Harmonic 3","Harmonic 4","Harmonic 5","Harmonic 6","Harmonic 7","Harmonic 8"}};
static void vstext(int kind,int j,int word,char *out){
 int n=(word>>8)&127;
 if(!j){wtext(8,((word*100+128)>>8)-6400,out);return;}
 if(kind==13&&j>=8&&j<12){wtext(3,40+(n*48+63)/127,out);return;}
 wtext(kind==13&&j>=4&&j<=7?12:kind==14&&(j==4||j==5)?3:2,n,out);
}
static void op_header(int j,int word,char *dst){
    if(wr_active()>=13)for(int i=0;i<16;i++)if(drids[i]==opids[j]){vstext(wr_active(),i,word,dst);return;}'''),('full=on==12','full=on>=13?vs_long[on-13]:on==12'),('shorts=on==12','shorts=on>=13?vs_short[on-13]:on==12'),('                names[i]=(dr==1', '''                if(kind>=13){
                    names[i]=vs_short[kind-13][j];v[i]=(word>>8)&127;
                    vstext(kind,j,word,buf[i]);continue;
                }
                names[i]=(dr==1'''))
 # Apply final hardware grid over the two initial pages.
 import west_layout as west
 glyphs=[[round(row[round(i*128/20)]*112) for i in range(21)] for row in west.tables[:4]]
 inc=(Path(__file__).parent/'syn119.inc').read_text().replace('BANK119',str(glyphs).replace('[','{').replace(']','}'))
 f=root/'waverider/page.c'
 s=f.read_text()
 a=b=s.index('                else if(j==7 && dr!=3)',s.index('void wr_page_draw(void *view, void *canvas)\n{'))
 s=s[:a]+'''                else if(kind>=13){
                    if(!j)dr_icon(canvas,cx,y+16,0,0,v[i]);
                    else if(kind==13){
                        if(j==1)vxy119(canvas,v[1],v[2]);
                        /* CZ DET is bipolar. VECTOR starts at the neutral frame. */
                        else if(j==3)sprite57(canvas,cx,y+16,7,60+(v[i]*60+63)/127);
                        else if(j>=4&&j<8)wave119(canvas,cx,y+15,v[i]);
                        else if(j>=8&&j<12)interval119(canvas,cx,v[i],buf[i]);
                        else if(j>=12)dr_icon(canvas,cx,y+16,0,15,v[i]);
                    }else if(j==1)spec119(canvas,view,v,meter==3);
                    else if(j==4||j==5)spec40(canvas,cx,y+16,8-j,v[i]); /* WAVE ODD, TLT */
                    else if(j==6)inh119(canvas,cx,y,v[i]);
                    else if(j==7)dr_icon(canvas,cx,y+16,0,15,v[i]);
                    else if(j>=8)partial119(canvas,cx,y,v[i]);
                }
'''+s[b:]
 target='void tw_samples111(void *,void *,int);'
 assert s.count(target)==1
 f.write_text(s.replace(target,inc+'\n'+target))
 change('waverider/page.c',('''                label25(canvas,cx,y,(i!=meter&&show25(i))?buf[i]:names[i]);
                if(locks[i])invert25(canvas,cx,y,26);''','''                int interval=kind==13&&page&&i<4;
                int shared=!page&&i>=1&&((kind==13&&i<=2)||(kind==14&&i<=3&&i!=meter));
                label25(canvas,cx,y,(i!=meter&&!interval&&show25(i))?buf[i]:names[i]);
                if(locks[i])invert25(canvas,cx,y,shared?7:26);'''))
