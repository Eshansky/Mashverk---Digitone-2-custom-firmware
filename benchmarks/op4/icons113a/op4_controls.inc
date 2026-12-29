int ep_group(int t){
 if(t<0||t>15)return 0;
 if(t<4)return 1;
 if(t==4)return 2;
 return t==5||t==11||t==12||t==14?3:4;
}
/* ColdFire only. Raw frame and p-lock slot IDs remain the HW1 ones. */
static int op_decode(int j,int word){
    int x=(word>>8)-(int)oplo[j];
    if(x<0)x=0;
    if(x>opspan[j])x=opspan[j];
    return (x*optop[j]+opspan[j]/2)/opspan[j];
}
static const char *const op_wave[]={"SIN","TRI","SAW","SQR","HALF","ABS","P25","P12","NOIS","PINK"};
static const char *const op_phase[]={"ALL","CAR","MOD","FREE","RAND"};
static const char *const op_env[]={"OFF","ON","AUTO"};
static void op_text(int j,int v,int fixed,char *dst){
    const char *s=0;
    int dec=0;
    if(j>=44){
        if(v==64){dst[0]='O';dst[1]='F';dst[2]='F';dst[3]=0;return;}
        *dst++=v<64?'L':'H';
        v=v<64?64-v:v-64;
    }
    if(j==0)v++;
    if(j==2){dst[0]='A'+v;dst[1]=0;return;}
    if(j==3)s=op_phase[v];
    if(j==7)s=op_env[v];
    if(j>=40 && j<44)s=op_wave[v>9?9:v];
    if(j>=8 && j<40){
        if(!(j&7))s=fixed?"FIX":"RAT";
        if((j&7)==1){
            if(fixed){
                v=op_hz[v]; /* hundredths Hz */
                if(v<1000)dec=2;
                else if(v<10000){v=(v+5)/10;dec=1;}
                else v=(v+50)/100;
            }else{v=(v+1)*25;dec=2;}
        }
    }
    if(s){while(*s)*dst++=*s++;*dst=0;return;}
    if(j==4 || (j>=8 && j<40 && (j&7)==2)){
        int n=v-64;
        if(n)*dst++=n<0?'-':'+';
        v=n<0?-n:n;
        if(v>32){int d=n<0?32:31;v=32+((v-32)*68+d/2)/d;}
    }
    char tmp[9];int k=0;
    do{
        if(dec && k==dec)tmp[k++]='.';
        tmp[k++]=(char)('0'+v%10);v/=10;
    }while(v || (dec && k<=dec+1));
    while(k)*dst++=tmp[--k];
    *dst=0;
}
static int wvalue(int j,int word){
    if(j==8||j==15)return ((word*100+128)>>8)-6400;
    int x=(word>>8)&127;
    int max=j==16?3:127;
    return x>max?max:x;
}
static void wtext(int j,int x,char *d){
    static const char *const folds[]={"TRI","SIN","WRAP","RECT"};
    const char *s=0;
    if(j==16)s=folds[x];
    if(!j)for(int k=0;k<8;k++)if(x==wsteps[k]){s=wbase[k];break;}
    if(j==12)s=x==0?"SIN":x==42?"TRI":x==84?"SAW":x==127?"SQR":0;
    if(s){while(*s)*d++=*s++;*d=0;return;}
    if(j==8||j==15){
        if(x<0){*d++='-';x=-x;}
        if(x>=1000)*d++='0'+x/1000;
        *d++='0'+x/100%10;*d++='.';*d++='0'+x/10%10;*d++='0'+x%10;*d=0;return;
    }
    if(j==6){
        int a=x-64,n=a<0?(-a*500+32)/64:(a*500+31)/63;
        if(a)*d++=a<0?'-':'+';
        *d++='0';*d++='.';*d++='0'+n/100;*d++='0'+n/10%10;*d++='0'+n%10;*d=0;return;
    }
    if(j==9){
        int n=(wsync342(x)*100+171)/342;
        *d++='0'+n/100;*d++='.';*d++='0'+n/10%10;*d++='0'+n%10;*d=0;return;
    }
    if(j==3||j==4||j==18||j==19){
        x-=64;
        if(x<0){*d++='-';x=-x;}else if(x)*d++='+';
    }
    if(x>=100)*d++='0'+x/100;
    if(x>=10)*d++='0'+x/10%10;
    *d++='0'+x%10;*d=0;
}
static void drtext(int d,int j,int word,char *dst){
 int x=(word>>8)&127;
 if(!j){wtext(8,((word*100+128)>>8)-6400,dst);return;}
 if(d==4){
  if(j==8){const char *s=drmodels[4][(x*3+63)/127];while(*s)*dst++=*s++;*dst=0;return;}
  if(j==6){wtext(3,x,dst);return;}
  if(j==14){int a=x-64;wtext(3,64+(a<0?-((-a*24+32)/64):(a*24+31)/63),dst);return;}
  /* The DSP maps the 128 positions to time and click frequency. */
  wtext(2,x,dst);return;
 }
 if(d==3 && j==8){wtext(3,x,dst);return;}
 if(d==3 && j==1){dst[0]=x<64?'R':'W';dst[1]=0;return;}
 if(j==1){
  const char *s=drmodels[d][(x*3+63)/127];
  while(*s)*dst++=*s++;
  *dst=0;return;
 }
 wtext(2,x,dst);
}
static int scdecode(int j,int word){
 int x=(word>>8)&127;
 if(j==22||j==30)return x<117?(x*11+63)/127:10+(x-114)/3;
 int val=(x*sctop[j]+scspan[j]/2)/scspan[j];
 return val>sctop[j]?sctop[j]:val;
}
static void sctext(int j,int word,char *dst){
 if(!j){wtext(8,((word*100+128)>>8)-6400,dst);return;}
 int val=scdecode(j,word);
 if(j>=16){
    static const char *const cm[]={"OFF","TRIG","GATE","LOOP"},*const rm[]={"OFF","TRIG","STEP","SMTH","WALK"};
    static const char *const target[]={"OFF","FLD","BIA","SFT","MIX","FM","AM","TIM","MOD","TUN","LEV","RAT","RATQ","FIN","SYM"};
    const char *s=j==19?cm[val]:j==27?rm[val]:j==21?(val?"ON":"OFF"):j==29?(val?"CRV":"INT"):(j==22||j==30)?target[val]:0;
    if(s){while(*s)*dst++=*s++;*dst=0;return;}
    if(j==18||j==23||j==26||j==31){wtext(3,val,dst);return;}
 }
 if(j==2||j==4||j==9){wtext(3,val,dst);return;}
 if(j==8){wtext(8,(val+1)*25,dst);return;}
 if(j==1||j==10||j==11){
  static const char *const wave[]={"SIN","TRI","SAW","SQR"};
  const char *s=j==11?(val?"LOW":"AUD"):wave[val];
  while(*s)*dst++=*s++;
  *dst=0;return;
 }
 wtext(2,val,dst);
}
static const char *const twfull[]={"Tune 1","Sample 1","Filter 1","Decay 1","Tune 2","Sample 2","Sample Balance","Loop 2","Pitch Variation","Layer Probability","Layer Mode","Trigger Rate"};
static const char *const twshort[]={"TUN1","SMP1","FLT1","DEC1","TUN2","SMP2","MIX","LOOP","VAR","PROB","MODE","RATE"};
static void twtext(int j,int word,char *dst){
    int x=(word>>8)&127;
    if(!j||j==4){wtext(8,((word*100+128)>>8)-6400,dst);return;}
    if(j==1||j==5){
        int n=x<64?64-x:x-63;
        *dst++='0'+n/10;*dst++='0'+n%10;*dst++=' ';
        const char *r=x<64?"REV":"FWD";
        while(*r)*dst++=*r++;
        *dst=0;return;
    }
    if(j==10){const char *s=x<32?"MIX":x<96?"ALT":"PRB";while(*s)*dst++=*s++;*dst=0;return;}
    if(j==11){wtext(2,1+(x>>3),dst);return;}
    if(j==9){wtext(2,(x*100+63)/127,dst);while(*dst)dst++;*dst++='%';*dst=0;return;}
    if(j==8){wtext(2,x,dst);return;}
    if(j==7){*dst++='O';*dst++=x>=64?'N':'F';if(x<64)*dst++='F';*dst=0;return;}
    wtext(j==2||j==6?3:2,x,dst);
}
static void op_header(int j,int word,char *dst){
    if(wr_active()==12)for(int i=0;i<12;i++)if(drids[i]==opids[j]){twtext(i,word,dst);return;}
    if(wr_active()>=6)for(int i=0;i<(wr_active()==6?32:wr_active()==12?12:16);i++)if((wr_active()==6?scids:drids)[i]==opids[j]){if(wr_active()>6)drtext(wr_active()==9?0:wr_active()>=10?wr_active()-7:wr_active()-6,i,word,dst);else sctext(i,word,dst);return;}
    if(wr_active()==5)for(int i=0;i<40;i++)if(czids[i]==opids[j]){cztext(i,czdecode(i,(word>>8)&127),dst);return;}
    if(wr_active()==4)for(int i=0;i<32;i++)if(chids[i]==opids[j]){int dest=KIT_POINTER && UI_TRACK<16?chdecode(28,KIT_POINTER[52+1163u*UI_TRACK+20+2*chslots[28]]):0;chtext(i,chdecode(i,(word>>8)&127),dest,dst);return;}
    if(wr_active()==3)for(int i=0;i<22;i++)if(wids[i]==opids[j]){wtext(i,wvalue(i,word),dst);return;}
    int fixed=0;
    if(j>=8 && j<40 && (j&7)<2 && KIT_POINTER && UI_TRACK<16){
        int m=j&~7;
        int x=KIT_POINTER[52+1163u*UI_TRACK+20+2*op_param_slots[m]];
        fixed=op_decode(m,x<<8);
    }
    int v=j<40?op_decode(j,word):(word>>8)&127;
    if(j>=8 && j<40 && !(j&7))fixed=v;
    op_text(j,v,fixed,dst);
    if(j>=44 && v!=64){
        *dst++=v<64?'L':'H';*dst++='P';
        int hz=op_cut[v],n=0;char digits[5];
        do{digits[n++]='0'+hz%10;hz/=10;}while(hz);
        while(n)*dst++=digits[--n];
        *dst++='H';*dst++='z';*dst=0;
    }
    if(fixed && (j&7)==1){while(*dst)dst++;*dst++='H';*dst++='z';*dst=0;}
}
OP_CALLBACKS
#define OP_TYPE(i) ((u32 *)(0x4243325cu+68u*(i)+4))
static void op_formats(int enable){
    /* Slot 46 doubles as WAVETONE TYPE. Restore its actual range on exit. */
    static u32 saved_limit __attribute__((section(".data")))=0;
    u32 *record=(u32 *)RECORD(czids[7]);
    if(enable){
        saved_limit=record[3];
        if(wr_active()==5)record[3]=0x7f00;
    }else record[3]=saved_limit;
    static u32 save[48][6] __attribute__((section(".data")))={{0}};
    for(int j=0;j<48;j++){
        u32 id=opids[j],*r=(u32 *)RECORD(id),*t=OP_TYPE(id);
        if(enable){
            save[j][0]=r[13]; save[j][1]=r[5];
            r[13]=(u32)op_cb[j];
            for(int k=0;k<4;k++)save[j][2+k]=t[k];
            /* Use an ordinary coarse encoder type, not a 1/256 pitch or FM ratio knob. */
            if(r[5]){
                r[5]=0;
                for(int k=0;k<4;k++)t[k]=OP_TYPE(252)[k];
            }
        }else{
            r[13]=save[j][0];r[5]=save[j][1];
            for(int k=0;k<4;k++)t[k]=save[j][2+k];
        }
    }
}
/* Sort only the final destination vector. Keep the actual IDs when selecting a row. */
void op_sort(u32 **v){
    int wave=wr_active()>=3,n=wr_active()==12?12:wr_active()==6?32:wr_active()>6?16:wr_active()==3?22:wave&&wr_active()!=5?32:40;
    const unsigned short *ids=wr_active()>6?drids:wr_active()==6?scids:wr_active()==5?czids:wr_active()==4?chids:wave?wids:opui;
    if((!wave && wr_active()!=2) || !v || !v[0] || v[1]<v[0] || v[1]-v[0]>101)return;
    u32 *at[40];int count=0;
    for(u32 *p=v[0];p<v[1];p++){
        for(int j=0;j<n;j++)if(*p==ids[j]){
            if(count==n)return;
            at[count++]=p;break;
        }
    }
    if(count==n)for(int j=0;j<n;j++)*at[j]=ids[j];
}
u32 op_group(u32 rec){
    if(wr_active()>=6)for(int j=0;j<(wr_active()==6?32:wr_active()==12?12:16);j++)if(rec==(wr_active()==6?scids:drids)[j])return 1;
    if(wr_active()==5)for(int j=0;j<40;j++)if(rec==czids[j])return 1;
    if(wr_active()>=3)for(int j=0;j<32;j++)if(rec==wids[j])return 1;
    if(wr_active()==2)for(int j=0;j<40;j++)if(rec==opids[j])return 1;
    return ((u32 (*)(u32))0x400dbce8)(rec);
}
