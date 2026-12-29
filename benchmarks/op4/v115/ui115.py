from pathlib import Path
import json,shutil,math
v=Path(__file__).parent
y=v.parent/'icons113a'
def edit(name,*pairs):
 p=v/name
 s=(y/name if name!='fx100.py' else y.parent/'insert105'/name).read_text()
 for a,b in pairs:
  assert a in s,(name,a)
  s=s.replace(a,b)
 p.write_text(s)
edit('common100.inc',('0x2000?4:', '0x2000?5:(x&0xf000)==0x5000?4:'),('return m==3?0x7000', 'return m==4?0x5000:m==3?0x7000'))
edit('store.inc',('if(m==4)return v;', 'if(m==5)return v;\n    if(m==4)m=7;'),('|| m==6)','|| m==6 || m==7)'),('tag100(m==5?', 'tag100(m==7?4:m==5?'))
edit('select.inc',('which>4','which>5'),('which==4','which==5'),('which==3?init100[1]:init100[0]','init100[which>=2&&which<=4?which-2:0]'),('was==2||was==3','was==2||was==3||was==4'))
edit('selector.inc',('shift_visible==4','shift_visible==5'),('menu_type<4','menu_type<5'),('id<=368','id<=376'))
edit('button.inc',('is_shift==4','is_shift==5'),('menu_type-1:4','menu_type-1:5'),('menu_type<4','menu_type<5'))
edit('extra.inc',('if(m==4)','if(m==5)'),('m==2||','m!=3||'),('m==3?8:0','m==4?16:m==3?8:0'))
edit('fx100.py',('sync=[',"""fx.append(('Disperser',[
 ('Focus A','FRQ1',127,43),('Bandwidth A','BW1',127,56),('Stages A','STG1',127,127),('Blend A','BLD1',127,127),
 ('Focus B','FRQ2',127,73),('Bandwidth B','BW2',127,65),('Stages B','STG2',127,85),('Disperser Mix','MIX',127,127)]))
sync=["""),('100[2][','100[3]['))
edit('insert_ui.py',('m<2||m==4','m<2||m==5'),('368','376'),('47+int','55+int'),('367+int','375+int'),('369,%','377,%'))
freq=[round(45*(14000/45)**(n/127)) for n in range(128)]
bw=[round(35*(6000/35)**(n/127)) for n in range(128)]
edit('draw.inc',('shift_visible==4','shift_visible==5'),('m>3)return','m>4)return'),('"TAPE","REVERSE"','"TAPE","REVERSE","DISPERSER"'),('i<5;i++){\n        int y=46-8*i;', 'i<6;i++){\n        int y=48-7*i;'),('}else if(menu_type==3){','''}else if(menu_type==5){
        static const signed char sw[]={0,0,0,0,0,1,7,-9,8,-7,4,1,-5,-2,3,3,1,-2,-3,-2,0,1,2,2,1,0,-1,-1,-1,0,0,0};
        for(int j=1;j<32;j++)pulse_ramp(c,4+j,34+sw[j-1],5+j,34+sw[j]);
    }else if(menu_type==3){'''),('if(limit100(m,j)==1){','''if(m==4 && (j&3)<3){
            static const u16 hz[2][128]={'''+','.join('{'+','.join(map(str,a))+'}' for a in (freq,bw))+'''};
            if((j&3)==2){
                for(int t=0;t<4;t++){
                    int k=n*4-127*t;
                    box73(c,x+t*5,y+10,4,11);
                    if(k>0)line69(c,x+1+t*5,y+11,2,k>=127?9:1+8*k/127,0);
                }
                if(turn)name=number69(b,n);
            }else{
                dial99(c,x,y+7,n,0);
                if(turn){
                    int h=hz[j&1][n];
                    char *d=b+10;*d=0;
                    do{*--d='0'+h%10;h/=10;}while(h);
                    name=d;
                }
            }
        }else if(limit100(m,j)==1){'''))
edit('op4_hw2.py',('op4/icons113a','op4/v115'),('  rows=[]','  groups.extend([west.slots[:16]]*2)\n  rows=[]'),('sl_synth[11]', 'sl_synth[13]'))
edit('op4_extra.py',('op4/icons113a','op4/v115'))
edit('control72.py',("'tw_desc')","'tw_desc','vec_desc','spec_desc')"),(',2,2,2,2,2)',',2,2,2,2,2,2,2)'),('#10,%d1','#12,%d1'))
edit('hw21_weights.py',('values=values[:16]', 'values=values[:16]+[15000,17500]'),('GR_TYPES 16','GR_TYPES 18'))
edit('op4_cf.py',('op4/icons113a','op4/v115'),('10,13,15,4)', '10,16,17,13,15,4)'),('cf.MACHINE_NAMES[15]',"cf.MACHINE_NAMES[16]=('VECTOR','VEC')\ncf.MACHINE_NAMES[17]=('SPECTRAL','SPC')\ncf.MACHINE_NAMES[15]"),*[(f'cmpi.l #15,%d{k}',f'cmpi.l #16,%d{k}\n    beq.s {lab}\n    cmpi.l #17,%d{k}\n    beq.s {lab}\n    cmpi.l #15,%d{k}') for k,lab in [(0,'wave_slot'),(3,'op_32')]],(' return op4_trim.pages_only(s)',r''' for tag,names in [('vec',['VECTOR XY','VECTOR OSC']),('spec',['SPECTRAL','PARTIALS'])]:
  s+='\n.align 2\n'+tag+'_desc:\n'
  for k in range(2):s+=f'.long {tag}{k},{tag}{k},'+','.join(map(str,dr.ids[8*k:8*k+8]))+',10\n'
  for k,name in enumerate(names):s+=pages._rep(tag+str(k),name)+'\n'
 return op4_trim.pages_only(s)'''))
edit('op4_trim.py',("type<=15","type<=17"),("m<=15","m<=17"),('13,14,15)','13,14,15,16,17)'),("'#15,%'","'#17,%'"),('TYPES_LAST=15','TYPES_LAST=17'),(' return s\ndef prune',r''' for n,tag in [(12,'vec'),(13,'spec')]:
  s=s.replace('op_normal: ',f'op_normal: cmpi.l #{n},%d0\n    bne.s {tag}_more\n    moveq #2,%d0\n    rts\n{tag}_more: ')
  s=s.replace('op_else: ',f'op_else: cmpi.l #{n},%d0\n    bne.s {tag}_next\n    move.l %sp@(16),%d0\n    cmpi.l #2,%d0\n    bcc.w 6b\n    moveq #44,%d1\n    mulu.w %d1,%d0\n    addi.l #{tag}_desc,%d0\n    bra.w 2f\n{tag}_next: ')
 return s
def prune'''),(' for name in [\'waverider/page.c\'',""" from panels115 import patch
 patch(root)
 for name in ['waverider/page.c'"""),("  from artwork import syn","""  def vector(c):
   c.box(6,1,27,20)
   for x in (6,27):
    for y in (1,20):c.fill(x-1,y-1,x+1,y+1)
   c.line(6,20,19,8);c.line(19,8,27,20);c.line(6,1,19,8);c.line(19,8,27,1);c.fill(17,6,21,10)
  def spectrum(c):
   for j,h in enumerate([4,10,16,8,5,15,20,11,5,3]):
    x=2+3*j;c.fill(x,21-h,x+1,20)
  m.ORDER+=('VECTOR','SPECTRAL')
  m.TYPE_ICON.update({16:'VECTOR',17:'SPECTRAL'})
  m._DRAW.update(VECTOR=vector,SPECTRAL=spectrum)
  from artwork import syn"""))
