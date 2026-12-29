    if(kind>=2&&kind<=12){
        int dr=kind==9?0:kind>=10?kind-7:kind-6,west=kind>=6,cz=kind==5,ch=kind==4,w=kind>=3;
        if((unsigned)page>=(kind==12?1:kind==6?4:west?2:cz?5:kind==3?3:w?4:6))page=0;
        wr_names();
        char buf[8][10];
        const char *names[8];
        int v[8];
        u8 flag,locks[8]={0};
        int dest=ch&&page==3?chdecode(28,(GET_VALUE(view,chids[28],&flag)>>8)&127):0;
        int metal_type=0;
        if((dr==2||dr==0) && page==1){
            flag=0;
            metal_type=(((GET_VALUE(view,drids[1],&flag)>>8)&127)*3+63)/127;
        }
        int alg=w?0:op_decode(0,GET_VALUE(view,opids[0],&flag));
        for(int i=0;i<8;i++){
            int j=(!w&&!page)?opglobal[i]:page*8+i;
            if((kind==3&&j>=22)){v[i]=0;continue;}
            flag=0;int word=GET_VALUE(view,kind>=7?drids[j]:west?scids[j]:cz?czids[j]:ch?chids[j]:w?wids[j]:opids[j],&flag);
            locks[i]=flag;
            if(kind>=7){
                if(kind==12){names[i]=twshort[j];v[i]=(word>>8)&127;twtext(j,word,buf[i]);continue;}
                names[i]=(dr==1 && j==5)?snare_f[(v[1]*3+63)/127]:(dr==2 && j==13)?metal_f[metal_type]:drlabels[dr][j];v[i]=(word>>8)&127;
                if(!dr && (j==5||j==14)){
                    int m=j==5?(v[1]*3+63)/127:metal_type;
                    names[i]=(j==5?perc_f:perc_g)[m?m-1:0];
                }
                drtext(dr,j,word,buf[i]);
                continue;
            }
            if(west){
                static const char shortname[][4]={"TUN","WAV","SYM","FLD","BIA","SFT","MIX","LEV","RAT","FIN","WAV","RNG","FM","AM","TIM","MOD","RIS","FAL","CRV","MOD","HLD","RST","DST","DEP","RTE","SLW","BIA","MOD","STP","LNK","DST","DEP"};
                names[i]=shortname[j];v[i]=scdecode(j,word);
                sctext(j,word,buf[i]);continue;
            }
            if(cz){
                static const char shortname[][5]={"W.A","W.B","LIN","MOD","TUN","INT","DET","XMOD","D.A","D.B","L.A","L.B","K.A","K.B","S.A","S.B"};
                v[i]=czdecode(j,(word>>8)&127);names[i]=j<16?shortname[j]:czlabels[j];
                cztext(j,v[i],buf[i]);continue;
            }
            if(ch){
                static const char shortname[][4]={
                 "TN1","DT1","PW1","LV1","TN2","DT2","PW2","LV2",
                 "WAV","TUN","LEV","PWM","REG","CLK","DEC","NOI",
                 "IN1","IN2","IN3","LEN","RAT","DIR","VIB","SPD",
                 "S1","S2","S3","S4","DST","SPD","MOD","DEP"};
                names[i]=shortname[j];v[i]=chdecode(j,(word>>8)&127);
                chtext(j,v[i],dest,buf[i]);continue;
            }
            if(w){v[i]=wvalue(j,word);names[i]=wlabels[j];wtext(j,v[i],buf[i]);continue;}
            v[i]=page==5?(word>>8)&127:op_decode(j,word);
            names[i]=oplabel[j];
            op_text(j,v[i],v[0],buf[i]);
        }
        if(kind==6&&page>=2)motion45(canvas,page,v);
        if(ch&&page>=2)chplot(canvas,page,v);
        if(kind==3){
            static const char shortname[][4]={
              "BAS","CTR","WID","TLT","ODD","CMB","SHF","FND",
              "TUN","SNC","SUB","NOI","WAV","MIX","LEV","TN2",
              "TYP","FLD","BIA","SYM","FBK","DMP","",""};
            for(int i=0;i<8;i++)names[i]=shortname[page*8+i];

        }
        if(!w && page>0 && page<5){
            static const char *const envnames[]={"MOD","FRQ","FIN","LEV","DLY","ATK","DEC","END"};
            for(int i=0;i<8;i++)names[i]=envnames[i];
            if(v[0])names[1]="Hz";
            ade25(canvas,v);
        }
        static const char *const gl[]={"ALG","FBO","FBK","DTN","PHS","AMT","TIM","ENV"};
        static const char *const wl[]={"W.A","W.B","W.C","W.D","F.A","F.B","F.C","F.D"};
        if(!w && (page==0 || page==5))for(int i=0;i<8;i++)names[i]=page?wl[i]:gl[i];
        extern int smp_func_held, smp_dsp_load(void), smp_skipped_any(void);
        if(!w&&!page)route25(canvas,alg,v[1],v[2]);
        int meter=smp_func_held?((w||!page)?3:0):-1;
        if(kind>=7 && dr<=2 && page==1)dr_band63(canvas,v[2],v[3],meter==3);
        if(smp_func_held){
            int load=smp_dsp_load();

            names[meter]=smp_skipped_any()?"SKIP":"CPU";
            char *p=buf[meter];
            if(load<0){*p++='-';*p++='-';}
            else{
                if(load>999)load=999;
                if(load>=100)*p++='0'+load/100;
                if(load>=10)*p++='0'+load/10%10;
                *p++='0'+load%10;*p++='%';
            }
            *p=0;
        }
        for(int i=0;i<8;i++){
            int x=24+26*(i&3),y=i<4?27:0,j=8*page+i;
            if(kind>=7){
                int cx=x+9;
                if(i==meter)label25(canvas,cx,y+13,buf[i]);
                else if(kind==12){
                    int z=v[i];
                    if(i==1||i==5){
                        int n=z>=64?z-63:64-z,sign=z>=64?1:-1;
                        char num[4];wtext(2,n,num);label25(canvas,cx,y+17,num);
                        for(int t=-9;t<=9;t++){px(canvas,cx+t,y+8);px(canvas,cx+t,y+24);}
                        for(int t=8;t<=24;t++){px(canvas,cx-9,y+t);px(canvas,cx+9,y+t);}
                        if((u32)n<=*(volatile u32 *)0x468613ccu){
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
                else if(j==7 && dr!=3)sprite57(canvas,cx,y+16,dr==4?0:dr+1,v[i]);
                else if(dr==3 && j==14)sprite57(canvas,cx,y+16,9,v[i]);
                else if(dr==4){
                    if(j==8)ratio44(canvas,cx,y+7,0,buf[i]);
                    else if(j==1){
                        int last=0;
                        for(int t=0;t<=18;t++){
                            int q=t<9?t:t-9,a=q*(9-q),b=(a*6+10)/20;
                            int h=(b*(127-v[i])+(t==18?0:6)*v[i]+63)/127;
                            if(t>=9)h=-h;
                            if(t)op_line(canvas,cx+t-10,y+16+last,cx+t-9,y+16+h);
                            last=h;
                        }
                    }
                    else if(j==6||j==14)dial25(canvas,x,y+7,v[i],1);
                    else if(j==2||j==12||j==5||j==9){
                        /* FM DRUM SDEP, HOLD (reserve the musical-note endpoint), WaveTone dial. */
                        u32 fn=j==5?0x400c0a58u:j==9?0x400c0822u:0x400bc836u;
                        int z=j==5?(v[i]*126+63)/127:v[i];
                        ((void(*)(int,int,void*,int,int,int))fn)(0,z<<8,canvas,x,y+8,0);
                    }
                    else dr_icon(canvas,cx,y+16,0,!j?0:j==11?8:2,v[i]);
                }
                else if(dr==3){
                    if(j==1)selector44(canvas,cx,y+7,v[i]>=64,1,buf[i]);
                    else if(j==0||j==15||j==14||j==6||j==3||j==13)
                        dr_icon(canvas,cx,y+16,0,j==6?2:j==3||j==13?8:j,v[i]);
                    else if(j==4||j==5||j==10||j==11)dr_icon(canvas,cx,y+16,0,j==4||j==10?5:6,v[i]);
                    else dial25(canvas,x,y+7,v[i],j==8);
                }
                else if(j==10||j==11){ /* Shared graph already drawn before p-lock inversion. */ }
                else if(!dr && j==14)dial25(canvas,x,y+7,v[i],0);
                else if(j==1)dr_type61(canvas,cx,y+16,buf[i]);
                else if(dr<2 && j==12)dr_click61(canvas,cx,y+16,v[i]);
                else if(dr==1 && j==14)dr_snap61(canvas,cx,y+16,v[i]);
                else if(j==3||j==5||j==6||(dr==2&&j>=12&&j<=14)){
                    /* Same pitch-depth and round controls as KICK PENV and CTUN. */
                    u32 fn=(j==3||j==14)?0x400bc836u:0x400c0822u;
                    ((void(*)(int,int,void*,int,int,int))fn)(0,v[i]<<8,canvas,x,y+8,0);
                }
                else dr_icon(canvas,cx,y+16,dr,j==12?8:j,v[i]);
                label25(canvas,cx,y,(i!=meter&&show25(i))?buf[i]:names[i]);
                if(locks[i])invert25(canvas,cx,y,26);
                continue;
            }
            if(w&&(!ch||page<2)){
                int cx=x+9;
                if(kind==6&&page>=2){
                    if(i==meter)label25(canvas,cx,y+13,buf[i]);
                    else if(i==3)selector44(canvas,cx,y+7,v[i],page==2?3:4,buf[i]);
                    else if(i==4)dial25(canvas,x,y+7,v[i],0);
                    else if(i==5)selector44(canvas,cx,y+7,v[i],1,buf[i]);
                    else if(i==6)ratio44(canvas,cx,y+7,0,buf[i]);
                    else if(i==7)dial25(canvas,x,y+7,v[i],1);
                    label25(canvas,cx,y,(i!=meter&&show25(i))?buf[i]:names[i]);
                    if(locks[i])invert25(canvas,cx,y,i<3?7:26);
                    continue;
                }
                if(kind==3&&j>=22){
                    bitmap25(canvas,0x446452a8,x+1,y+7);
                    continue;
                }
                if(i==meter)label25(canvas,cx,y+13,buf[i]);
                else if(kind==3&&j==10)sprite57(canvas,cx,y+16,5,v[i]);
                else if(cz&&j==6)sprite57(canvas,cx,y+16,7,v[i]);
                else if(west&&j==5)sprite57(canvas,cx,y+16,8,v[i]);
                else if(cz&&(j==2||j==3))selector44(canvas,cx,y+7,v[i],j==2?3:2,buf[i]);
                else if(west&&j==8)ratio44(canvas,cx,y+7,0,buf[i]);
                else syn40(canvas,view,cx,y+16,kind,j,v);
                label25(canvas,cx,y,(i!=meter&&show25(i))?buf[i]:names[i]);
                if(locks[i])invert25(canvas,cx,y,26);
                continue;
            }
            int graph=(w||!page)?i<4:(page>0&&page<5&&i>=4);
            int value=v[i],bip=0,mode=0,choice=0;
            if(cz){
                mode=j==12||j==13;
                bip=j>=4&&j<=6;
                if(bip||j>=16)value=(value*127+cztop[j]/2)/cztop[j];
                choice=j==14||j==15;
            }else if(ch){
                mode=j==12;
                choice=j==21||(j>=28&&j<=30);
                bip=chpitch(j,dest);
            }else if(w){
                if(j==15)value=(value+6450)/100;
                bip=j==4||j==15;
            }else{
                if(!page)j=opglobal[i];
                mode=j>=8&&j<40&&!i;
                choice=j==2||j==3||j==7|| (mode==0&&page>0&&page<5&&i==1);
                bip=j==4||(j>=8&&j<40&&i==2);
            }
            /* On a graph use C/D for diagnostics. Else use one icon + caption. */
            const char *caption=show25(i)&&(!choice||graph)?buf[i]:names[i];
            if(graph&&meter==3&&i==2)caption=names[3];
            if(i==meter)caption=graph?buf[i]:names[i];
            label25(canvas,x+9,y,caption);
            if(!graph){
                if(i==meter)label25(canvas,x+9,y+13,buf[i]);
                else if(!w&&!page&&j==5)sprite57(canvas,x+9,y+16,4,value);
                else if(ch&&j==22)sprite57(canvas,x+9,y+16,6,value);
                else if(!w&&!page&&(j==3||j==7))selector44(canvas,x+9,y+7,value,j==3?4:2,buf[i]);
                else if(!w&&page>0&&page<5&&i==1)ratio44(canvas,x+9,y+7,page,buf[i]);
                else if(mode)switch25(canvas,x,y+7,value);

                else if(!w&&page==5&&i<4)op_wave_icon(canvas,x+9,y+16,value);
                else if(!w&&page==5){
                    int d=w_abs(value-64),dir=value<64?1:-1,k=x+9+dir*(7-d*14/64);
                    op_line(canvas,x+9-8*dir,20,k,20);
                    op_line(canvas,k,20,x+9+8*dir,d?10:20);
                }else if(choice){
                    label25(canvas,x+9,y+13,buf[i]);
                }else dial25(canvas,x,y+7,value,bip);
            }
            if(locks[i])invert25(canvas,x+9,y,graph?7:26);
        }
        ((void (*)(void *,void *,int))method(view,184))(view,canvas,0);
        PAGE_DOTS(view,canvas,kind==12?1:kind==6?4:west?2:cz?5:kind==3?3:w?4:6,page,7);
        return;
    }
