/* Paint the name only after drawing this CYCLE page, never in the shared
   8-byte parameter formatter. Keep pattern ID, status overlays and guards. */
static void banner134(void *c){
    int id=cy_title134;
    if(!id||id>128||!c)return;
    u32 *a=c,*p=(u32 *)a[4];
    if(!p||a[1]!=128||a[2]!=64||a[3]!=2)return;
    const volatile u8 *f=(const volatile u8 *)(0x468a0000u+72u*(id-1));
    const volatile u8 *name=f+20;
    char s[54];int len=0;
    if(*(const volatile u32 *)f){
        for(int j=0;j<51;j++){
            int x=name[j];
            if(!x)break;
            if(x>=128){
                int b=j<50?name[j+1]:0;
                if((x==208||x==209)&&b>=128&&b<192){
                    int n=(x-208)*64+b-144;
                    x=(n==-15||n==65)?160:(unsigned)n<64?128+(n&31):'?';
                    j++;
                }else{
                    while(j<50&&(name[j+1]&192)==128)j++;
                    x='?';
                }
            }
            s[len++]=x>=32&&x!=127?x:'?';
        }
    }
    if(!len)for(int j=0;j<5;j++)s[len++]="EMPTY"[j];
    s[len]=0;
    for(int x=19;x<128;x++)p[2*x+1]&=~1023u;
    line111(c,21,56,s,len,104);
    for(int x=19;x<127;x++)p[2*x+1]^=0x3feu;
}
