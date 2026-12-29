from pathlib import Path
w=Path(__file__).resolve().parent
def src(file,*ed):
 t=(Path('scripts')/file).read_text()
 for a,b in ed:
  assert a in t,(file,a)
  t=t.replace(a,b)
 (w/file).write_text(t)
def ref(name):return 'str(Path(__file__).with_name("'+name+'"))'
def local(name):return ('scripts/'+name,'../benchmarks/op4/twin107/'+name)
src('control72.py',("'dr4_desc')","'dr4_desc','tw_desc')"),('5,4,2,2,2,2)','5,4,2,2,2,2,1)'),('#9,%d1','#10,%d1'))
src('op4_hw2.py',('rows=[]','groups.append([west.slots[i] for i in (0,2,3,4,6)])\n  rows=[]'),('sl_synth[10]', 'sl_synth[11]'),local('op4_controls.inc'))
src('op4_trim.py',('on<=11','on<=12'),('type<=14','type<=15'),('m <= 14','m <= 15'),('m<=14','m<=15'),('13,14)','13,14,15)'),("'#14,%'","'#15,%'"),('pages.TYPES_LAST=14','pages.TYPES_LAST=15'),("'EP-73','KICK')","'EP-73','KICK','TWIN')"),("{5:'PERC',14:","{15:'TWIN',5:'PERC',14:"),("'EP-73':piano","'TWIN':twin,'EP-73':piano"),('  def piano(c):','''  def twin(c):
   for y,dir in [(5,1),(16,-1)]:
    c.line(2,y,31,y)
    for i in range(13):
     x=16+dir*(2*i-12);v=(13-i)//3
     c.line(x,y-v,x,y+v)
  def piano(c):'''),(' return s\ndef prune',''' s=s.replace('op_normal: cmpi.l', 'op_normal: cmpi.l #11,%d0\\n    bne.s tw_more\\n    moveq #1,%d0\\n    rts\\ntw_more: cmpi.l')
 s=s.replace('op_else: ', 'op_else: cmpi.l #11,%d0\\n    bne.s tw_next\\n    tst.l %sp@(16)\\n    bne.w 6b\\n    move.l #tw_desc,%d0\\n    bra.w 2f\\ntw_next: ')
 return s
def prune'''),(' prune(root)\n',''' prune(root)
 from pathlib import Path
 def sub(name,a,b):
  path=root/name
  data=path.read_text()
  assert a in data,a
  path.write_text(data.replace(a,b))
 sub('sampler/rec.c','    if((type==5',"""    if(type==15 && track<16 && KIT && SOUND_TYPE(track)==15 && was!=15){
        u32 owner=UI_OWNER();
        static const u8 init[]={64,64,64,127,64,65,0,0};
        for(int j=0;owner&&j<8;j++){
            u32 ps=PARAM_SET(owner,drids[j],track);
            if(ps)SET_VALUE(ps,drids[j],(u32)init[j]<<8,track,0,0,1);
        }
    }
    if((type==5""")
 addr=next(int(l.split()[0],16) for l in Path(__file__).with_name("symbols").read_text().splitlines() if l.endswith(" ready_count"))
 sub('waverider/page.c','    if(smp_overlay_dirty){',"""    static u32 shown __attribute__((section(".data")))=0;
    u32 n=*(volatile u32 *)TWREADY;
    if(shown!=n){shown=n;if(wr_active()==12)smp_overlay_dirty=1;}
    if(smp_overlay_dirty){""".replace("TWREADY",hex(addr)+"u"))
 sub('sampler/link.c','    periods++;',"""    static u32 ack107 __attribute__((section(".data")))=0;
    ((void (*)(u32,u32))0x46860000u)(h,ack107);
    periods++;""")
 sub('sampler/link.c','    if (v[0] == POS_MAGIC) {','    if (v[0] == POS_MAGIC) { ack107=v[56];')
 for name in ['waverider/page.c','sampler/rec.c','sampler/link.c','sampler/fmt.c']:
  (Path(__file__).parent/('generated-'+Path(name).name)).write_text((root/name).read_text())
'''))
src('op4_cf.py',('cf.MACHINE_NAMES[7]',"cf.MACHINE_NAMES[15]=('TWIN','TWN')\ncf.MACHINE_NAMES[7]"),('9,10,13,4)','9,10,13,15,4)'),('cmpi.l #14,%d0','cmpi.l #15,%d0\n    beq.s wave_slot\n    cmpi.l #14,%d0'),('cmpi.l #14,%d3','cmpi.l #15,%d3\n    beq.s op_32\n    cmpi.l #14,%d3'),(' return op4_trim.pages_only(s)', ''' s+='\\n.align 2\\ntw_desc: .long tw_title,tw_title,'+','.join(map(str,dr.ids[:8]))+',10\\n'+pages._rep('tw_title','TWIN')+'\\n'
 return op4_trim.pages_only(s)'''),('wr_active()==6?32:16','wr_active()==6?32:wr_active()==12?8:16'),('names_on<=11','names_on<=12'),('on<=11','on<=12'),('int n=on==3','int n=on==12?8:on==3'),('full=on==3','full=on==12?twfull:on==3'),('shorts=on==3','shorts=on==12?twshort:on==3'),local('op4_draw.inc'))
src('op4_extra.py',local('accel65.inc'),local('west_quant.inc'))
src('accel65.inc',('t<=14','t<=15'),('if(t==6)return','if(t==15)return j==0||j==4?TUNING:j==7?CHOICE:DIAL;\n        if(t==6)return'))
src('west_quant.inc',('s[SOUND_TYPE]==14) &&','s[SOUND_TYPE]==14||s[SOUND_TYPE]==15) &&'),('s[SOUND_TYPE]==10?32:16','s[SOUND_TYPE]==10?32:s[SOUND_TYPE]==15?8:16'),('                if(smp_func_held){','''                int twin=s[SOUND_TYPE]==15;
                if(twin && j!=0 && j!=4){
                    int x=(old>>8)&127;
                    if(j==7)return dir>0?32512:0;
                    if(smp_func_held && (j==1||j==5))return (127-x)<<8;
                    if(smp_func_held && (j==2||j==6))return (dir>0?(x<64?64:127):(x>64?64:0))<<8;
                    int step=native_turn(id);
                    if((j==1||j==5) && speed<6)step=dir;
                    x+=step?step:dir;
                    return x<0?0:x>127?32512:x<<8;
                }
                if(smp_func_held){'''),('if(!j)','if(!j||twin)'))
src('op4_controls.inc',('t>14','t>15'),('wr_active()==6?32:16','wr_active()==6?32:wr_active()==12?8:16'),('n=wr_active()==6?', 'n=wr_active()==12?8:wr_active()==6?'),('static void op_header(int j,int word,char *dst){','''static const char *const twfull[]={"Tune 1","Sample 1","Filter 1","Decay 1","Tune 2","Sample 2","Sample Balance","Loop 2"};
static const char *const twshort[]={"TUN1","SMP1","FLT1","DEC1","TUN2","SMP2","MIX","LOOP"};
static void twtext(int j,int word,char *dst){
    int x=(word>>8)&127;
    if(!j||j==4){wtext(8,((word*100+128)>>8)-6400,dst);return;}
    if(j==1||j==5){
        if(x<64)*dst++='-';
        wtext(2,x<64?64-x:x-63,dst);return;
    }
    if(j==7){*dst++='O';*dst++=x>=64?'N':'F';if(x<64)*dst++='F';*dst=0;return;}
    wtext(j==2||j==6?3:2,x,dst);
}
static void op_header(int j,int word,char *dst){
    if(wr_active()==12)for(int i=0;i<8;i++)if(drids[i]==opids[j]){twtext(i,word,dst);return;}'''))
src('op4_draw.inc',('kind<=11','kind<=12'),('kind==6?4:west','kind==12?1:kind==6?4:west'),('                names[i]=(dr==1', '''                if(kind==12){names[i]=twshort[j];v[i]=(word>>8)&127;twtext(j,word,buf[i]);continue;}
                names[i]=(dr==1'''),('                else if(j==7 && dr!=3)', '''                else if(kind==12){
                    int z=v[i];
                    if(i==1||i==5){
                        int n=z>=64?z-63:64-z,sign=z>=64?1:-1;
                        char num[4];wtext(2,n,num);label25(canvas,cx,y+17,num);
                        for(int t=-9;t<=9;t++){px(canvas,cx+t,y+8);px(canvas,cx+t,y+24);}
                        for(int t=8;t<=24;t++){px(canvas,cx-9,y+t);px(canvas,cx+9,y+t);}
                        if((u32)n<=*(volatile u32 *)TWIN_READY){
                            op_line(canvas,cx-5,y+12,cx+5,y+12);
                            for(int t=1;t<=2;t++){px(canvas,cx+sign*(5-t),y+12+t);px(canvas,cx+sign*(5-t),y+12-t);}
                        }else for(int t=-4;t<=4;t+=4)px(canvas,cx+t,y+12);
                    }else if(i==7)switch25(canvas,x,y+7,z>=64);
                    else if(i==3)dr_icon(canvas,cx,y+16,0,2,z);
                    else if(i==0||i==4)dr_icon(canvas,cx,y+16,0,0,z);
                    else if(i==2){
                        int len=(z<64?64-z:z-64)*8/64;
                        for(int t=-8;t<=8;t++){
                            int d=(z<64?t:-t)+len-6;
                            px(canvas,cx+t,y+16+len/2-(d<=0?0:d>len?len:d));
                        }
                    }else dial25(canvas,x,y+7,z,1);
                }
                else if(j==7 && dr!=3)'''))
sy={s.split()[2]:int(s.split()[0],16) for s in (w/'symbols').read_text().splitlines() if len(s.split())==3}
p=w/'op4_draw.inc';p.write_text(p.read_text().replace('TWIN_READY',hex(sy['ready_count'])+'u'))
src('hw21_weights.py',('    14: 9817,','    14: 9817,\n    15: 8500,'),('values[:15]', 'values[:16]'),('GR_TYPES 15','GR_TYPES 16'))
p=w.parent/'insert105/cf.py'
(w/'cf.py').write_text('import op4_cf,hw21_weights\n'+p.read_text().replace('op4/insert105/','op4/twin107/'))
