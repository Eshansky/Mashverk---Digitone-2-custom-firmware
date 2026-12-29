from pathlib import Path
import re
from drum_layout import ids
def install(root):
 page=root/'waverider/page.c';fmt=root/'sampler/fmt.c';rec=root/'sampler/rec.c'
 for file in (page,fmt,rec):
  s=file.read_text()
  key='static const unsigned short cyids[24]='
  assert key in s
  s=s.replace(key,'static const unsigned short spids[18]={'+','.join(map(str,ids[:16]+[238,237]))+'};\n'+key)
  file.write_text(s)
 def change(path,*pairs):
  s=path.read_text()
  for a,b in pairs:
   assert a in s,a
   s=s.replace(a,b)
  path.write_text(s)
 def cut(path,a,b,new=''):
  s=path.read_text();i=s.index(a);j=s.index(b,i);path.write_text(s[:i]+new+s[j:])
 cut(rec,'    if(type==7 && track','    if(type==6 && track')
 change(rec,('vi[2][16]', 'vi[2][18]'),('22, 12, 8, 4}};', '22, 12, 8, 4, 64, 0}};'),
 ('''for(int j=0;owner&&j<16;j++){
            u32 ps=PARAM_SET(owner,drids[j],track);
            if(ps)SET_VALUE(ps,drids[j],(u32)vi''','''for(int j=0;owner&&j<(type==17?18:16);j++){
            u32 ps=PARAM_SET(owner,spids[j],track);
            if(ps)SET_VALUE(ps,spids[j],(u32)vi'''))
 change(fmt,('t==18?24:16','t==18?24:t==17?18:16'),('t==18?cyids:drids','t==18?cyids:t==17?spids:drids'),
 ('s[SOUND_TYPE]==18?24:16','s[SOUND_TYPE]==18?24:s[SOUND_TYPE]==17?18:16'),
 ('s[SOUND_TYPE]==18?cyids:drids','s[SOUND_TYPE]==18?cyids:s[SOUND_TYPE]==17?spids:drids'),
 ('if(j==18)return old;', 'if(j==18)return dir>0?32512:0;'),
 ('j==15||j==19?CHOICE','j==15||j==18||j==19?CHOICE'),
 ('if(s[SOUND_TYPE]==17&&(j==4||j==5))','if(s[SOUND_TYPE]==17&&j==17)return snap_dial(x,dir)<<8;\n                        if(s[SOUND_TYPE]==17&&(j==4||j==5||j==16))'),
 ('t==7?22:', ''),('t==7?wids:',''),('if(t==7)return j==8||j==15?TUNING:j==16?CHOICE:DIAL;',''),
 ('(s[SOUND_TYPE]==6||s[SOUND_TYPE]==7)', 's[SOUND_TYPE]==6'),
 ('int w=s[SOUND_TYPE]==7;', 'const int w=0;'))
 change(page,
 ('    /* Slot 46 doubles','''    /* SHFT uses the reset-to-centre lane. Keep the stock bounds for other engines. */
    static u32 bounds141[2] __attribute__((section(".data")))={0};
    u32 *shft141=(u32*)RECORD(238);
    if(enable){
        bounds141[0]=shft141[2];bounds141[1]=shft141[3];
        if(wr_active()==14){shft141[2]=0;shft141[3]=32512;}
    }else{shft141[2]=bounds141[0];shft141[3]=bounds141[1];}
    /* Slot 46 doubles'''),
 ('if(rec==cyids[18]&&wr_active()==15)return 0;','if(wr_active()==3)for(int j=0;j<48;j++)if(rec==opids[j])return 0;'),
 ('wr_active()==15?24:', 'wr_active()==15?24:wr_active()==14?18:'),
 ('wr_active()>=15?cyids:', 'wr_active()>=15?cyids:wr_active()==14?spids:'),
 ('if(ids==cyids && count==23){\n        for(int j=0;j<23;j++)*at[j]=cyids[j+(j>=18)];\n    }else if(count==n)', 'if(count==n)'),
 ('on==15?24:', 'on==15?24:on==14?18:'),
 ('on==15?cyids:drids', 'on==15?cyids:on==14?spids:drids'),
 ('"H7","H8"}','"H7","H8","SHFT","COMB"}'),('"Harmonic 8"}','"Harmonic 8","Spectral Shift","Spectral Comb"}'),
 ('"LEV","-","WAV"','"LEV","SYNC","WAV"'),('"Sub Level","-"','"Sub Level","Hard Sync 1 to 2"'),
 ('if(j==18){out[0]=0;return;}', '''if(j==18){const char *s=n>=64?"ON":"OFF";while((*out++=*s++)){}return;}'''),
 ('if(kind==13&&j>=8&&j<12)', 'if(kind==14&&j==16){wtext(6,n,out);return;}\n if(kind==13&&j>=8&&j<12)'),
 ('kind==15?3:kind==12?', '(kind==15||kind==14)?3:kind==12?'),
 ('if(j==18){bitmap25(c,0x446452a8,77,34);continue;}', ''),
 ('}else if(i==1)dr_icon(c,x,y+16,0,15,v[i]);','}else if(i==1)dr_icon(c,x,y+16,0,15,v[i]);\n            else if(i==2)selector44(c,x,y+7,v[i]>=64,1,buf[i]);'),
 ('    if(kind==16){\n        wr_names();bus135','''    if(kind==3){
        wr_names();
        label25(canvas,72,31,"WAVE REMOVED");label25(canvas,72,16,"FUNC + SYN");
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);return;
    }
    if(kind==14&&page==2){
        wr_names();sp141(view,canvas);
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
        PAGE_DOTS(view,canvas,3,page,7);return;
    }
    if(kind==16){
        wr_names();bus135'''),
 ('int h=(GET_VALUE(view,drids[8+i],&flag)>>8)&127;', '''int h=(GET_VALUE(view,drids[8+i],&flag)>>8)&127;
            if(i==2||i==5)h=(h*(127-((GET_VALUE(view,231,&flag)>>8)&127))+63)/127;
            if(i){int sh=((GET_VALUE(view,230,&flag)>>8)&127)-64;x+=sh*(step/2)/64;}'''),
 ('void wr_page_draw(void *view, void *canvas)\n{',Path(__file__).with_name('spec141.inc').read_text()+'\nvoid wr_page_draw(void *view, void *canvas)\n{'),
 ('wr_active()==3?22:32','32'),('wr_active()==3?wids:chids','chids'),
 ('on==3?22:', ''),('on==3?wids:', ''),('on==3?wlong:', ''),('on==3?wlabels:', ''),
 ('if(on>=3 && on<=15)','if(on>=4 && on<=15)'),
 ('if(wr_active()==3)for(int i=0;i<22;i++)if(wids[i]==opids[j]){wtext(i,wvalue(i,word),dst);return;}',''),
 ('if(wr_active()>=3)for(int j=0;j<32;j++)if(rec==wids[j])','if(wr_active()==4)for(int j=0;j<32;j++)if(rec==chids[j])'),
 ('wr_active()==3?22:', ''),('wave?wids:opui','opui'),
 ('if(w){v[i]=wvalue(j,word);names[i]=wlabels[j];wtext(j,v[i],buf[i]);continue;}',''),
 ('ch?chids[j]:w?wids[j]:opids[j]','ch?chids[j]:opids[j]'))
 cut(page,'        if(kind==3){\n            static const char shortname','        if(!w && page>0')
