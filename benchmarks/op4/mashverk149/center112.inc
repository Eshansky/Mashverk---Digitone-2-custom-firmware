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
