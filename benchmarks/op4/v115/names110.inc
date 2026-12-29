/* Read the file list in place. Never borrow a pointer into the audio payload.
 * Volatile byte reads also handle the word-aligned (not long-aligned) table. */
#define TW110_SECTION __attribute__((noinline))
#define TW110_U32(x) (*(volatile u32 *)(x))
#define TW110_TEXT(c,x,y,s) TEXT(c,0x44507ee0u,x,y,0,"%s",s)
TW110_SECTION int name110(int n,char *s){
    unsigned slot=(unsigned)n-1;
    if(slot>=64){s[0]=0;return 0;}
    const volatile u8 *f=(const volatile u8 *)TWADDR_bank+slot*76;
    const volatile u32 *rev=(const volatile u32 *)TWADDR_rev109+slot;
    u32 stamp=*rev,state=TW110_U32(TWADDR_phase);
    const char *msg=0;
    int len=0;
    if(state==0)msg="BANK OFF";
    else if(state==4)msg="BANK ERROR";
    else if(TW110_U32(TWADDR_mutating))msg="UPDATING";
    else if(!(f[4]|f[5]|f[6]|f[7]))msg=state==1?"LOADING":"- EMPTY -";
    else if(!((volatile u32 *)TWADDR_ready109)[slot])msg="LOADING";
    else{
        for(int j=0;j<63;j++){
            int a=f[j+12];
            if(!a)break;
            if(a>=128){
                int b=j<62?f[j+13]:0;
                if((a==208||a==209)&&b>=128&&b<192){
                    int ch=(a-208)*64+b-144;
                    a=(ch==-15||ch==65)?160:(unsigned)ch<64?128+(ch&31):'?';
                    j++;
                }else{
                    while(j<62&&(f[13+j]&192)==128)j++;
                    a='?';
                }
            }
            s[len++]=a>=32&&a!=127?a:'?';
        }
        if(!len)msg="UNTITLED";
        if(*rev!=stamp||TW110_U32(TWADDR_mutating))msg="UPDATING";
    }
    if(msg){len=0;while(*msg)s[len++]=*msg++;}
    s[len]=0;return len;
}
    static const u8 advance[]={3,2,4,6,6,4,4,2,3,3,4,4,3,4,2,4,4,4,4,4,4,4,4,4,4,4,2,3,4,4,4,4,6,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,3,4,3,4,4,3,4,4,4,4,4,3,4,4,2,3,4,2,4,4,4,4,4,4,4,3,4,4,4,4,4,4,4,2,4,5};

static int textwidth111(u8 ch){
    return ch>=128?6:ch>=32?advance[ch-32]:4;
}
static int fit111(const char *s,int len,int w){
    int j=0;
    while(j<len && j<36){
        w-=textwidth111((u8)s[j]);
        if(w<0)break;
        j++;
    }
    return j;
}
TW110_SECTION void line111(void *c,int x,int y,const char *s,int len,int w){
    char str[37];
    int j=fit111(s,len,w);
    if(j<len){
        j=fit111(s,len-4,w-28);
        for(int i=0;i<j;i++)str[i]=s[i];
        str[j++]='.';str[j++]='.';
        for(int i=4;i>0;i--)str[j++]=s[len-i];
    }else for(int i=0;i<j;i++)str[i]=s[i];
    /* Native face has no Cyrillic. Reserve a 6px cell for each
       custom glyph, draw only bounded 5x5 dots in it, never pass UTF-8. */
    static const u8 ru[][5]={
       {14,17,31,17,17},{31,16,30,17,30},{30,17,30,17,30},{31,16,16,16,16},
       {6,10,10,31,17},{31,16,30,16,31},{21,21,14,21,21},{30,1,14,1,30},
       {17,19,21,25,17},{10,4,19,21,25},{17,18,28,18,17},{7,9,9,9,17},
       {17,27,21,17,17},{17,17,31,17,17},{14,17,17,17,14},{31,17,17,17,17},
       {30,17,30,16,16},{15,16,16,16,15},{31,4,4,4,4},{17,17,15,1,14},
       {4,14,21,14,4},{17,10,4,10,17},{18,18,18,31,1},{17,17,15,1,1},
       {21,21,21,21,31},{21,21,21,31,1},{24,8,14,9,14},{17,17,29,21,29},
       {16,16,30,17,30},{30,1,15,1,30},{18,21,29,21,18},{15,17,15,9,17},
       {10,31,16,30,31}
    };
    /* Measured advances for ASCII 32..126 in the OS 1.11 face.
       Keep each native text call bounded and split at custom glyphs. */
    str[j]=0;

    for(int i=0;i<j;){
        if((u8)str[i]>=128){
            int index=(u8)str[i++]-128;
            if(index<=32)for(int row=0;row<5;row++)for(int col=0;col<5;col++)
                if(ru[index][row]&(16>>col))px(c,x+col,y+4-row);
            x+=6;
        }else{
            int pos=x,first=i;
            while(i<j&&i-first<14&&(u8)str[i]<128){
                unsigned a=(u8)str[i++]-32u;
                x+=a<95?advance[a]:4;
            }
            char save=str[i];str[i]=0;
            TW110_TEXT(c,pos,y,str+first);
            str[i]=save;
        }
    }
}

static void highlight111(void *c,int x,int y,int w,int h){
    u32 *a=c,*p=(u32 *)a[4];
    if(!p||a[1]!=128||a[2]!=64||a[3]!=2)return;
    for(int k=x;k<x+w;k++)
        for(int z=y;z<y+h;z++)p[k*2+(z>>5)]^=0x80000000u>>(z&31);
}
extern int smp_func_held, smp_dsp_load(void), smp_skipped_any(void);
/* Page 1 has two identical two-encoder sample selectors. Direction and
   slot are projections of the original signed SMP word, including locks. */
/* The text area is wider only above the numeric fields.  Keep the
   smallest native type and the measured glyph advances. */
#define TW_WIDTH 56
#define TW_LEFT 43
#define TW_NOW (*(volatile u32 *)0x4058e8d4u)
typedef struct {u32 start; u32 key; u32 due; int more;} tw_caption;
static tw_caption captions[2] __attribute__((section(".data")))={{0}};
static int sep112(u8 c){return c==' '||c=='-'||c=='_'||c=='.';}
static void centered112(void *c,const char *s,int length,int y){
    while(length>1&&*s==' '){s++;length--;}
    while(length>1&&s[length-1]==' ')length--;
    int width=0;
    for(int k=0;k<length;k++)width+=textwidth111((u8)s[k]);
    line111(c,TW_LEFT+(TW_WIDTH-width)/2,y,s,length,TW_WIDTH);
}
static void caption112(void *c,int i,int n,int y,const char *s,int len){
    tw_caption *st=&captions[i];
    u32 now=TW_NOW,hash=n;
    for(int j=0;j<len;j++)hash=hash*33u+(u8)s[j];
    if(st->key!=hash){st->key=hash;st->start=now;}
    st->more=0;
    int first=fit111(s,len,TW_WIDTH);
    if(first==len){
        centered112(c,s,len,y+17);
        op_line(c,47,y+12,94,y+12);
        return;
    }
    /* Fit whole words if possible. Otherwise fall back to splitting a
       single long token. Extra-long names rotate in stable two-line panes. */
    int at=0,second=0;
    u32 interval=(now-st->start)/2304u;
    for(int pane=0;pane<6;pane++){
        int left=len-at;
        first=fit111(s+at,left,TW_WIDTH);
        second=fit111(s+at+first,left-first,TW_WIDTH);
        if(first<left){
            int multiple=first+second<left, best=first, cost=500;
            for(int j=first;j>0;j--){
                if(!sep112(s[at+j-1])&&s[at+j]!=' ')continue;
                int rest=fit111(s+at+j,left-j,TW_WIDTH);
                if(!multiple&&j+rest<left)continue;
                if(multiple&&j<first-3)continue;
                int diff=multiple?first-j:2*j-left;
                if(diff<0)diff=-diff;
                if(diff<cost){cost=diff;best=j;}
            }
            first=best;second=fit111(s+at+first,left-first,TW_WIDTH);
            if(first+second<left){
                for(int j=second;j>second-4&&j>1;j--)
                    if(sep112(s[at+first+j-1])||s[at+first+j]==' '){second=j;break;}
            }
        }
        if(first+second<left||pane){
            st->more=1;st->due=now+2304u-(now-st->start)%2304u;
        }
        if(pane==0&&first+second==left)break;
        if(!interval)break;
        if(first+second==left){st->start=now;st->due=now+2304u;at=0;
            first=fit111(s,len,TW_WIDTH);second=fit111(s+first,len-first,TW_WIDTH);
            break;}
        at+=first+second;interval--;
    }
    centered112(c,s+at,first,y+20);
    if(second)centered112(c,s+at+first,second,y+12);
}
static int name_tick112(void){
    u32 now=TW_NOW;int dirty=0;
    for(int i=0;i<2;i++)if(captions[i].more&&(int)(now-captions[i].due)>=0){
        captions[i].more=0;dirty=1;
    }
    return dirty;
}
static void selector111(void *c,int i,int z,int lock){
    int y=i?0:27,n=z>=64?z-63:64-z,d=z>=64?1:-1;
    char key[64],num[3]={'0'+n/10,'0'+n%10,0};
    int len=name110(n,key);
    caption112(c,i,n,y,key,len);
    label25(c,58,y+2,num);
    op_line(c,49,y,67,y);op_line(c,49,y+9,67,y+9);
    op_line(c,49,y,49,y+9);op_line(c,67,y,67,y+9);
    if(show25(i*4+2))label25(c,84,y+2,d>0?"FWD":"REV");
    else{
        op_line(c,77,y+5,91,y+5);
        for(int k=1;k<=3;k++){
            px(c,84+d*(7-k),y+5+k);px(c,84+d*(7-k),y+5-k);
        }
    }
    if(lock)highlight111(c,42,y,58,26);
}
static void cell111(void *view,void *c,int k,int j){
    int x=24+26*(k&3),y=k<4?27:0;
    int first=j==0||j==3||j==4||j==6;
    if(first)x=(k&3)?103:21;
    int cx=x+9;
    u8 lock=0;
    int word=GET_VALUE(view,drids[j],&lock),z=(word>>8)&127;
    char text[10];
    twtext(j,word,text);
    if(j==0||j==4)dr_icon(c,cx,y+16,0,0,z);
    else if(j==3)dr_icon(c,cx,y+16,0,2,z);
    else if(j==8||j==9)dial25(c,x,y+7,z,0);
    else if(j==10)selector44(c,cx,y+7,(z+32)>>6,2,text);
    else if(j==11)ratio44(c,cx,y+7,0,text);
    else if(j==7)switch25(c,x,y+7,z>=64);
    else if(j==2){
        int len=(z<64?64-z:z-64)*8/64;
        for(int t=-8;t<=8;t++){
            int v=(z<64?t:-t)+len-6;
            px(c,cx+t,y+16+len/2-(v<=0?0:v>len?len:v));
        }
    }else dial25(c,x,y+7,z,1);
    label25(c,cx,y,show25(k)&&j!=10&&j!=11?text:twshort[j]);
    if(lock){if(first)highlight111(c,cx-11,y,23,26);else invert25(c,cx,y,26);}
}
static void meter111(void *c){
    int load=smp_dsp_load();
    char num[6],*q=num;
    if(load<0){*q++='-';*q++='-';}
    else{
        if(load>999)load=999;
        if(load>=100)*q++='0'+load/100;
        if(load>=10)*q++='0'+load/10%10;
        *q++='0'+load%10;*q++='%';
    }
    *q=0;
    label25(c,111,40,num);label25(c,111,27,smp_skipped_any()?"SKIP":"CPU");
}
TW110_SECTION void tw_samples111(void *view,void *c,int page){
    if(page){
        captions[0].more=captions[1].more=0;
        cell111(view,c,0,8);
        if(smp_func_held)meter111(c);else cell111(view,c,3,2);
        cell111(view,c,4,10);
        cell111(view,c,5,11);
        cell111(view,c,6,9);
        cell111(view,c,7,7);
        for(int i=1;i<3;i++){
            if(i==3&&smp_func_held)meter111(c);
            else bitmap25(c,0x446452a8,25+26*(i&3),i<4?34:7);
        }
        return;
    }
    for(int i=0;i<2;i++){
        u8 flag=0;
        int z=(GET_VALUE(view,drids[1+i*4],&flag)>>8)&127;
        selector111(c,i,z,flag);
        cell111(view,c,i*4,i*4);
        if(!i&&smp_func_held)meter111(c);
        else cell111(view,c,i*4+3,i?6:3);
    }
}
