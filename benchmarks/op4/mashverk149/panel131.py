from pathlib import Path
from layout131 import ids,initial,grid,duration
import json
base=Path(__file__).resolve().parent
def array(seq):return '{'+','.join(map(json.dumps,seq))+'}'
def extend131(root):
 page=root/'waverider/page.c';fmt=root/'sampler/fmt.c';rec=root/'sampler/rec.c'
 for file in (page,fmt,rec):
  s=file.read_text().replace('#include "wr_gen.h"','#include "wr_gen.h"\nstatic const unsigned short cyids[24]='+array(ids)+';')
  file.write_text(s)
 s=rec.read_text();i=s.index('static const u8 wtini');j=s.index('    if((type==16',i)
 rec.write_text(s[:i]+s[i:j].replace('[8]={64,0,0,64,0,0,0,104}','[24]='+array(initial)).replace('j<8','j<24').replace('drids','cyids')+s[j:])
 s=fmt.read_text().replace('t==9?40:16','t==9?40:t==18?24:16').replace('t==10?scids:drids','t==10?scids:t==18?cyids:drids')
 s=s.replace('if(t==18)return !j?TUNING:j==1||j==5?CHOICE:DIAL;', 'if(t==18)return j==0||j==8||j==16?TUNING:j==3||j==11||j==7||j==15||j==19?CHOICE:DIAL;')
 s=s.replace('s[SOUND_TYPE]==18?8:16','s[SOUND_TYPE]==18?24:16').replace('s[SOUND_TYPE]==10?scids:drids','s[SOUND_TYPE]==10?scids:s[SOUND_TYPE]==18?cyids:drids')
 s=s.replace('int twin=s[SOUND_TYPE]==15;', 'int twin=s[SOUND_TYPE]==15 || (s[SOUND_TYPE]==18&&(j==8||j==16));')
 s=s.replace('s[SOUND_TYPE]==18&&j==1)','s[SOUND_TYPE]==18&&(j==3||j==11))')
 a=s.index('if(s[SOUND_TYPE]==18&&j==5)');b=s.index('int x=old>>8;',a)
 s=s[:a]+'''if(s[SOUND_TYPE]==18){
                    int z=old>>8;
                    if(j==18)return old;
                    if(j==19){int h=(z>>5)+dir;return h<0?0:h>3?32512:(h*42+(h==3))<<8;}
                    if(j==7||j==15){z+=dir;return (z<0?0:z>9?9:z)<<8;}
                    if(j==4||j==12){
                        int anim=s[SOUND_VALUES+2*(j==4?48:37)];
                        if(anim>=5){int h=(z>>3)+dir;return h<0?0:h>15?32512:(h*127+7)/15<<8;}
                    }
                    if(smp_func_held&&(j==1||j==9||j==17))return dir>0?25600:0;
                }
                if(s[SOUND_TYPE]>=16 && j && !twin){
                    '''+s[b:]
 s=s.replace('if(twin && j!=0 && j!=4)','if(s[SOUND_TYPE]==15 && j!=0 && j!=4)')
 fmt.write_text(s)
 s=page.read_text()
 s=s.replace('wr_active()==15?8:','wr_active()==15?24:').replace('on==15?8:','on==15?24:').replace('kind==15?1:','kind==15?3:')
 s=s.replace('wr_active()==6?scids:drids','wr_active()==6?scids:wr_active()==15?cyids:drids').replace('wr_active()>6?drids:', 'wr_active()==15?cyids:wr_active()>6?drids:').replace('on==6?scids:drids','on==6?scids:on==15?cyids:drids')
 s=s.replace('opids[j]==drids[1]', '(opids[j]==cyids[3]||opids[j]==cyids[11])').replace('if(drids[i]==opids[j]){vstext','if((wr_active()==15?cyids:drids)[i]==opids[j]){vstext')
 short=['TUNE','LEV','POS','SLOT','SPD','ALEV','APOS','ANIM']*2+['TUNE','LEV','-','WAV','WRP1','SLW1','WRP2','SLW2']
 long=[f'{x} {n}' for n in [1,2] for x in ['Tune','Level','Position','Wave Slot','Speed','Animate Level','Animate Position','Animation']]+['Sub Tune','Sub Level','-','Sub Wave','Phase Warp 1','Position Slew 1','Phase Warp 2','Position Slew 2']
 s=s.replace('vs_short[3][16]','vs_short[3][24]').replace('vs_long[3][16]','vs_long[3][24]')
 for marker,names in [('{"TUN","TBL","POS"',short),('{"Tune","Wavetable","Position"',long)]:
  start=s.index(marker);s=s[:start]+array(names)+s[s.index('}',start)+1:]
 a=s.index(' if(kind==15){',s.index('static void vstext'));b=s.index(' if(kind==13&&j>=8',a)
 s=s[:a]+''' if(kind==15){
    if(j==8||j==16){
        int cents=((word*100+128)>>8)-6400;
        if(j==16)cents-=KIT_POINTER && UI_TRACK<16 && KIT_POINTER[52+1163*UI_TRACK+20+2*41]>=64 ? 2400 : 1200;
        wtext(8,cents,out);return;
    }
    if(j==3||j==11){int m=n+1;if(m>=100)*out++='1';if(m>=10)*out++='0'+(m/10)%10;*out++='0'+m%10;*out=0;return;}
    if(j==18){out[0]=0;return;}
    if(j==7||j==15||j==19||j==4||j==12){
        static const char *const anim[]={"EXPD","RMPD","TRI","RMPU","EXPU","LDN","LTRI","LSQR","LUP","RAND"};
        static const char *const wave[]={"TRI","SIN","SAW","SQR"};
        static const char *const grid[]='''+array(grid)+''';
        static const unsigned short ms[]='''+array(list(map(duration,range(128))))+''';
        const char *p;
        if(j==19)p=wave[n>>5];
        else if(j==7||j==15)p=anim[n>9?9:n];
        else if(KIT_POINTER && UI_TRACK<16 && KIT_POINTER[52+1163*UI_TRACK+20+2*(j==4?48:37)]>=5)p=grid[n>>3];
        else {
            int t=ms[n];
            if(t>=1000)*out++='0'+t/1000;
            if(t>=100)*out++='0'+(t/100)%10;
            *out++='0'+t/10%10;*out++='0'+t%10;*out=0;return;
        }
        while((*out++=*p++)){}return;
    }
    wtext(j==5||j==6||j==13||j==14||j==20||j==22?3:2,n,out);return;
 }
'''+s[b:]
 a=s.index('void wr_page_draw(void *view, void *canvas)\n{')
 s=s[:a]+(base/'panel131.inc').read_text()+s[a:]
 s=s.replace('        if(kind==12){\n            tw_samples111','''        if(kind==15){
            cycle131(view,canvas,page);
            ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
            PAGE_DOTS(view,canvas,3,page,7);return;
        }
        if(kind==12){
            tw_samples111''')
 a=s.index('                    else if(kind==15){');s=s[:a]+s[s.index('                    else if(kind==13){',a):]
 page.write_text(s)
 # HW143. Use the displayed (possibly locked) ANIM for the displayed SPD.
 s=page.read_text()
 a=s.index('        static const char *const grid[]=',s.index('static void vstext'))
 b=s.index('        const char *p;',a)
 tables=s[a:b].replace('ms[]','cy_ms134[]')
 s=s[:a]+s[b:]
 a=s.index('        else if(KIT_POINTER &&',s.index('static void vstext'))
 b=s.index('        while((*out++=*p++))',a)
 s=s[:a]+'''        else {speed134(out,n,KIT_POINTER && UI_TRACK<16 ? KIT_POINTER[52+1163*UI_TRACK+20+2*(j==4?48:37)] : 0);return;}
'''+s[b:]
 s=s.replace('static void vstext(',tables+'''static void speed134(char *out,int n,int mode){
    if(mode>=5){const char *p=grid[n>>3];while((*out++=*p++)){}return;}
    int t=cy_ms134[n];
    if(t>=1000)*out++='0'+t/1000;
    if(t>=100)*out++='0'+(t/100)%10;
    *out++='0'+t/10%10;*out++='0'+t%10;*out=0;
}
static void vstext(''')
 s=s.replace('void wr_screen(', (base/'meterui137.h').read_text()+(base/'uiwatch137.inc').read_text()+(base/'clock134.inc').read_text().replace('if(!cy_watch134)return 0;', 'if(follow_dirty137())return 1;\n    if(!cy_watch134)return 0;')+'\nvoid wr_screen(')
 assert 'int cy_dirty134' in s
 s=s.replace('    SCREEN_DRAW(screen, canvas);','    cy_painted134=0;cy_title134=0;FD137->shown=0;\n    SCREEN_DRAW(screen, canvas);\n    if(!cy_painted134)cy_watch134=0;')
 s=s.replace('    if(smp_overlay_dirty){','    if(cy_dirty134())smp_overlay_dirty=1;\n    if(smp_overlay_dirty){')
 s=s.replace('static void cycle131(', (base/'animate134.inc').read_text()+'\nstatic void cycle131(')
 page.write_text(s)
 link=root/'sampler/link.c'
 t=link.read_text().replace('    periods++;','''    periods++;
    /* The UI may be asleep between trigs. Keep only a time stamp, no PCM or drawing here. */
    extern volatile u32 cy_watch134,cy_hit134;
    u32 observe=cy_watch134;
    if(observe){
        u32 hits=*(volatile u16 *)0x80005e82u;
        for(int v=0;hits;hits>>=1,v++){
            if((hits&1) && SLOT_TRACK[v]==observe-1){
                cy_hit134=FRAMES;
                break;
            }
        }
    }''')
 link.write_text(t)

 s=page.read_text().replace('    sl_screen(1, 0);','    sl_screen(1, 0);\n    if(cy_title134)banner134(canvas);')
 s=s.replace('static void cycle131(', (base/'widgets134.inc').read_text()+'\nstatic void cycle131(')
 page.write_text(s+'\n'+(base/'banner134.inc').read_text())

 # The page descriptor uses the native empty cell. Keep old kit storage and
 # event IDs intact but omit SUB OCT from all new modulation selections.
 s=page.read_text()
 for a,b in [
   ('u32 wr_lfo_mask(u32 rec)\n{','u32 wr_lfo_mask(u32 rec)\n{\n    if(rec==cyids[18]&&wr_active()==15)return 0;'),
   ('if(count==n)for(int j=0;j<n;j++)*at[j]=ids[j];','''if(ids==cyids && count==23){
        for(int j=0;j<23;j++)*at[j]=cyids[j+(j>=18)];
    }else if(count==n)for(int j=0;j<n;j++)*at[j]=ids[j];''')]:
  assert a in s,a
  s=s.replace(a,b)
 page.write_text(s)
