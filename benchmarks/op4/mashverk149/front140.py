from pathlib import Path
p=Path("button.inc")
p.write_text(p.read_text().replace('if(flags&8)return 1;', 'if((flags&8)&&(!menu_view||(key!=11&&key!=14)))return 1;'))
p=Path("setup138.py")
s=p.read_text().replace(" return s\n",''' edit('    if(live77.held[idx]&bit){',"""    if(live77.held[idx]&bit){
        if(seq139.mode==2&&(key==11||key==14)&&(flags&25)==9&&!func&&!smp_question_up()&&same139())
            delta139(key==11?-1:1);""")
 return s
''')
p.write_text(s)
p=Path('draw.inc')
s=p.read_text()
i=s.index('                framed100(c,x,y,number69(b,(36*n')
j=s.index('            }else{',i)
s=s[:i]+'''                /* Bracket spans zero down to the allowed reduction. */
                int h=(14*n+63)/127;
                line69(c,x+1,y+22,17,1,0);
                for(int r=0;r<5;r++)line69(c,x+1,y+8+3*r,2,1,0);
                line69(c,x+9,y+22-h,1,1+h,0);
                line69(c,x+5,y+22-h,9,1,0);
                if(h>=4){
                    pulse_ramp(c,x+7,y+25-h,x+9,y+23-h);
                    pulse_ramp(c,x+9,y+23-h,x+11,y+25-h);
                }
                if(turn)name=number69(b,(36*n+63)/127);
            }else if(j==6){
                /* Gain has a dedicated baseline like the AMP level meter. */
                mix121(c,x,y,n);
                line69(c,x+15,y+20,5,1,0);line69(c,x+17,y+18,1,5,0);
                if(turn)name=number69(b,(18*n+63)/127);
'''+s[j:]
i=s.index('        }else if(m==6 && j==0)')
j=s.index('        }else if(m==7 && j==0',i)
s=s[:i]+'''        }else if(m==6){
            if(j==0){
                int bias=knob100(v,1)-64, round=knob100(v,2),prev=0;
                /* One phase plot for A..C. Fold a bipolar input and round its peaks. */
                box73(c,21,34,77,17);
                for(int k=24;k<96;k+=4)line69(c,k,42,1,1,0);
                for(int k=36;k<50;k+=3)line69(c,59,k,1,1,0);
                for(int k=-35;k<=35;k++){
                    int p=(((k*(128+6*n))/35+bias*2+128)&511);
                    int t=p<256?p-128:384-p;
                    int h=t*(16384+round*(128-(t<0?-t:t)))/16384;
                    h=42+(h*6+(h<0?-64:64))/128;
                    if(k>-35)pulse_ramp(c,58+k,prev,59+k,h);
                    prev=h;
                }
            }else if(j==3||j==4){
                int q=x+2+(n*14+63)/127;
                if(j==3){
                    line69(c,x,y+20,q-x+1,1,0);
                    pulse_ramp(c,q,y+20,q+2,y+10);
                    line69(c,q+2,y+10,x+17-q,1,0);
                }else{
                    line69(c,x,y+10,q-x-1,1,0);
                    pulse_ramp(c,q-2,y+10,q,y+20);
                    line69(c,q,y+20,x+19-q,1,0);
                }
                for(int h=8;h<24;h+=3)line69(c,q,y+h,1,1,0);
            }else if(j==5)dial99(c,x,y+7,n,1);
            else if(j==6)((void(*)(int,int,void*,int,int,int))0x400bc836u)(0,n<<8,c,x,y+8,0);
            else if(j==7)mix121(c,x,y,n);
            if(turn)name=number69(b,(j==1||j==5)?n-64:n);
'''+s[j:]
p.write_text(s)
p=Path('fix140.py')
s=p.read_text().replace("('if(j==6)inh119(canvas,cx,y,v[i]);','if(j==6)inh119(canvas,cx,y,v[i]);')","""('else if(kind>=13){\\n                    if(!j)', '''else if((kind==14&&j==6)||(dr==3&&j==11)||(dr==2&&j==14))inh119(canvas,cx,y,v[i]);
                else if(kind>=13){
                    if(!j)'''),('                    else if(j==6)inh119(canvas,cx,y,v[i]);',''),('                else if((dr==3&&j==11)||(dr==2&&j==14))inh119(canvas,cx,y,v[i]);','')""").replace("('if(t==19)return DIAL;', 'if(t==19)return DIAL;'),","")
s=s.replace('id==378||id==382','id==359||id==378||id==382').replace('id==352||','id==410||id==352||')
p.write_text(s)
