def cycle(root):
 def change(name,*pairs):
  f=root/name;t=f.read_text()
  for a,b in pairs:
   assert a in t,a
   t=t.replace(a,b)
  f.write_text(t)
 change('sampler/rec.c',('if((type==16||type==17)', '''if(type==18&&track<16&&KIT&&SOUND_TYPE(track)==18&&was!=18){
        static const u8 wtini[8]={64,0,0,64,0,0,0,104};
        u32 owner=UI_OWNER();
        for(int j=0;owner&&j<8;j++){
            u32 ps=PARAM_SET(owner,drids[j],track);
            if(ps)SET_VALUE(ps,drids[j],(u32)wtini[j]<<8,track,0,0,1);
        }
    }
    if((type==16||type==17)'''))
 change('sampler/fmt.c',('if(t==16||t==17)', 'if(t==18)return !j?TUNING:j==1||j==5?CHOICE:DIAL;\n        if(t==16||t==17)'),('t<=17)use','t<=18)use'),('||s[SOUND_TYPE]==17) && slot','||s[SOUND_TYPE]==17||s[SOUND_TYPE]==18) && slot'),('s[SOUND_TYPE]==15?12:16','s[SOUND_TYPE]==15?12:s[SOUND_TYPE]==18?8:16'),('if(s[SOUND_TYPE]>=16 && j){','''if(s[SOUND_TYPE]==18&&j==1){
                    int x=old>>8;
                    int next=smp_func_held?(dir>0?((x/16)+1)*16:((x+15)/16-1)*16):x+dir;
                    return next<0?0:next>127?32512:next<<8;
                }
                if(s[SOUND_TYPE]==18&&j==5)return dir>0?32512:0;
                if(s[SOUND_TYPE]==18&&smp_func_held&&(j==4||j==7))return dir>0?25600:0;
                if(s[SOUND_TYPE]>=16 && j){'''))
 change('waverider/page.c',('t>17)return 0;', 't>18)return 0;'),('on<=14','on<=15'),('kind<=14','kind<=15'),
 ('wr_active()==12?12:', 'wr_active()==15?8:wr_active()==12?12:'),('int n=on==12?12','int n=on==15?8:on==12?12'),
 ('kind==12?2:kind==6','kind==15?1:kind==12?2:kind==6'),
 ('vs_short[2][16]={','vs_short[3][16]={'),('vs_long[2][16]={','vs_long[3][16]={'),
 ('"H7","H8"}};', '"H7","H8"},{"TUN","TBL","POS","WRP","SUB","OCT","SLW","LEV"}};'),
 ('"Harmonic 8"}};', '"Harmonic 8"},{"Tune","Wavetable","Position","Phase Warp","Sub Level","Sub Octave","Position Slew","Level"}};'),
 (' if(kind==13&&j>=8&&j<12)', ''' if(kind==15){
    if(j==1){int m=n+1;if(m>=100)*out++='1';if(m>=10)*out++='0'+(m/10)%10;*out++='0'+m%10;*out=0;return;}
    if(j==5){out[0]='-';out[1]=n>=64?'2':'1';out[2]=0;return;}
    wtext(j==3?3:2,n,out);return;
 }
 if(kind==13&&j>=8&&j<12)'''),
 ('if(wr_active()>=13)for(int i=0;i<16;i++)','''if(wr_active()==15 && opids[j]==drids[1]){
        int n=(word>>8)&127;
        const volatile u8 *rec=(const volatile u8 *)(0x468a0000u+72u*n);
        if(*(const volatile u32 *)rec){
            int z=0;while(z<7 && rec[20+z]){dst[z]=(char)rec[20+z];z++;}dst[z]=0;
        }else{dst[0]='-';dst[1]='-';dst[2]=0;}
        return;
    }
    if(wr_active()>=13)for(int i=0;i<(wr_active()==15?8:16);i++)'''),
 ('                    else if(kind==13){','''                    else if(kind==15){
                        if(j==1||j==5){
                            ratio44(canvas,cx,y+7,0,buf[i]);
                            if(j==1 && *(volatile u32 *)(0x468a0000u+72u*v[i]))op_line(canvas,cx-5,y+20,cx+5,y+20);
                        }else if(j==7||j==4)dr_icon(canvas,cx,y+16,0,15,v[i]);
                        else dial25(canvas,x,y+7,v[i],j==3);
                    }
                    else if(kind==13){'''),
 ('if(shown!=n){shown=n;if(wr_active()==12)','if(shown!=n){shown=n;if(wr_active()==12||wr_active()==15)'))
