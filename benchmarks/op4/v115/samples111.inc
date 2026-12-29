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
    else if(j==7)switch25(c,x,y+7,z>=64);
    else if(j==2){
        int len=(z<64?64-z:z-64)*8/64;
        for(int t=-8;t<=8;t++){
            int v=(z<64?t:-t)+len-6;
            px(c,cx+t,y+16+len/2-(v<=0?0:v>len?len:v));
        }
    }else dial25(c,x,y+7,z,1);
    label25(c,cx,y,show25(k)?text:twshort[j]);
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
        cell111(view,c,0,2);
        cell111(view,c,7,7);
        for(int i=1;i<7;i++){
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
