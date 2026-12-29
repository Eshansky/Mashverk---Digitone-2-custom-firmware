from pathlib import Path
def edit(n,*pairs):
 p=Path(n);s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('fx100.py',('filters=[',"""fx.append(('Compressor',[
 ('Threshold','THR',127,79),('Ratio','RAT',127,64),('Attack','ATK',127,80),('Release','REL',127,64),
 ('Sidechain HP','SCF',127,0),('Max Reduction','RNG',127,64),('Makeup Gain','GAIN',127,14),('Compressor Mix','MIX',127,127)]))
filters=["""),('record100[5]', 'record100[6]'),('init100[5]', 'init100[6]'),('str(353+8*j+k)','str(402+k if j==5 else 353+8*j+k)'))
edit('common100.inc',('return (x&0xff80)==0x6000', 'return (x&0xff80)==0x5200?8:(x&0xff80)==0x6000'),('return m==6?', 'return m==8?0x5200:m==6?'))
edit('select.inc',('which>7','which>8'))
edit('selector.inc',('menu_type<7','menu_type<8'),('id<=392)','id<=392)||(id>=402 && id<=409)'))
edit('button.inc',('menu_type<7','menu_type<8'))
edit('store.inc',('|| m==9)', '|| m==9 || m==10)'))
edit('send.inc',('kind==7?0x6080','kind==8?0x5080:kind==7?0x6080'))
edit('insert_ui.py',('entry<=401','entry<=409'),('in fx100.fx for','in fx100.fx[:5] for'),('  assert len(r)==401*60+8', '''  assert len(r)==401*60+8
  for j,(name,short,high,ini) in enumerate(fx100.fx[5][1]):
   pos=len(r)-8
   r.extend(r[39*60+8:40*60+8])
   for k,v in [(8,15),(12,120+j),(16,0),(20,high<<8),(24,ini<<8),(32,-1),(36,-1),(40,-1),(44,0),(48,string(name)),(52,string('FX')),(56,string(short))]:
    struct.pack_into('>I',r,pos+k,v&0xffffffff)
  assert len(r)==409*60+8'''),("'80+int(anlg)'","'88+int(anlg)'"),("'400+int(anlg)'","'408+int(anlg)'"),('#402,%d0','#410,%d0'))
edit('draw.inc',('"DUB ECHO"}','"DUB ECHO","COMPRESSOR"}'),('if(first<2)','if(first<3)'),('    if(menu_type==6){','''    if(menu_type==8){
        line69(c,6,21,1,26,0);line69(c,6,21,32,1,0);
        for(int j=2;j<29;j+=3)line69(c,6+j,21+j,1,1,0);
        pulse_ramp(c,6,21,20,35);pulse_ramp(c,20,35,37,39);
        for(int j=23;j<34;j+=3)line69(c,20,j,1,1,0);
    }else if(menu_type==6){'''),('m>7 || m==5','m>8 || m==5'),('        if(m==6 && j==0){','''        if(m==8 && (j==0||j==1)){
            int t=3+(knob100(v,0)*11+63)/127;
            int ratio=knob100(v,1);
            int h=(16-t)*127/(127+ratio*6);
            if(!j){
                for(int i=0;i<16;i+=2)line69(c,x+1+i,y+7+i,1,1,0);
                pulse_ramp(c,x+1,y+7,x+1+t,y+7+t);
                pulse_ramp(c,x+1+t,y+7+t,x+17,y+7+t+h);
                for(int i=0;i<t;i+=2)line69(c,x+1+t,y+7+i,1,1,0);
                if(turn)name=number69(b,-48+(48*n+63)/127);
            }else{
                int q=10+(n*60+63)/127;
                b[0]='0'+q/10;b[1]='.';b[2]='0'+q%10;b[3]=0;
                framed100(c,x,y,b);
            }
        }else if(m==8 && (j==2||j==3)){
            int w=2+(n*14+63)/127;
            int a=j==2?7:22,z=29-a;
            pulse_ramp(c,x+1,y+a,x+1+w,y+z);
            if(w<16)line69(c,x+1+w,y+z,17-w,1,0);
            if(turn)name=number69(b,n);
        }else if(m==8 && j==4){
            int a=1+(n*12+63)/127;
            if(n)pulse_ramp(c,x+1,y+7,x+1+a,y+20);
            line69(c,x+1+(n?a:0),y+20,17-(n?a:0),1,0);
            if(!n)name="OFF";else if(turn)name=number69(b,n);
        }else if(m==8 && (j==5||j==6)){
            dial99(c,x,y+7,n,0);
            if(turn)name=number69(b,((j==5?36:18)*n+63)/127);
        }else if(m==6 && j==0){'''))
