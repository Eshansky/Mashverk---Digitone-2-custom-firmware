from pathlib import Path
def edit(n,a,b):
 f=Path(n);s=f.read_text();assert s.count(a)==1,(n,a);f.write_text(s.replace(a,b))
edit('insert_ui.py','(12,65),(16,0),(20,127<<8),(24,0)','(12,65),(16,-63<<8),(20,63<<8),(24,0)')
edit('fix140.py','if(id==350){','if(id==350||id==410){')
edit('filterstep140.py','exp=[0,32] if r!=394 else [1,64]','exp=[0,63] if r==410 else [0,32] if r!=394 else [1,64]')
# A bipolar native parameter has a signed 8.8 live value. The link has 7 bits.
edit('spread140c.py', 'if(a && *lane<=32512)spread140[i]=*lane>>8;', '''if(a){
            int v143=(short)*lane;
            spread140[i]=(v143>16128?63:v143< -16128?-63:v143>>8)&127;
        }''')
edit('spread140c.py','spread140[i]=apply(a,65,spread140[i]<<8,(x->y*(v[7]-16384))>>14)>>8;', '''int p143=((int)(spread140[i]^64)-64)*256+((x->y*(v[7]-16384))>>14);
                      spread140[i]=(p143>16128?63:p143< -16128?-63:p143>>8)&127;''')
edit('spread140c.py','if((s[199]&128)&&s[239]==0xb2){\n        bus139[150]=s[199]&127;', '''if((s[199]&128)&&(s[239]==0xb2||s[239]==0xb3)){
        int q=s[199]&127;
        bus139[150]=s[239]==0xb3?((q^64)-64):(q>63?63:q);''')
edit('spread140c.py','if(depth&&depth<128){s[199]=0x80|depth;s[239]=0xb2;}\n    else if((s[199]&128)&&s[239]==0xb2)', '''if(depth&&(depth<64||depth>=193)){s[199]=0x80|(depth&127);s[239]=0xb3;}
    else if((s[199]&128)&&(s[239]==0xb2||s[239]==0xb3))''')
edit('flt123.inc','''            int v=(((Get)0x4006538e)(view,410,&lock)>>8)&127;
            box73(c,77,34,17,17);
            int rise=(v*5+63)/127;
            for(int sign=-1;sign<=1;sign+=2){
                int dy=rise*sign;
                pulse_ramp(c,79,42+dy,82,42+dy);
                pulse_ramp(c,82,42+dy,88,42-dy);
                pulse_ramp(c,88,42-dy,91,42-dy);
            }''','''            int v=(short)((Get)0x4006538e)(view,410,&lock);
            int offset=(v*5+(v<0?-8064:8064))/16128;
            if(offset < -5)offset=-5;
            if(offset > 5)offset=5;
            box73(c,77,34,17,17);
            /* Left and right cutoff knees in the same frequency coordinates. */
            for(int side=0;side<2;side++){
                int knee=85+(side?offset:-offset),y=48-side*7;
                pulse_ramp(c,79,y,knee-1,y);
                pulse_ramp(c,knee-1,y,knee+1,y-4);
                pulse_ramp(c,knee+1,y-4,91,y-4);
            }''')
# Preserve exchange fields 0..59, follower view 64..91. GR uses 96..119 only.
edit('op4_trim.py','        shared[1]=occupied136;shared[0]++;','''        /* Four spare idle words, nibbles indexed by logical track. The ISR
           holds a transient across the gap between display polls. */
        for(unsigned j=0;j<4;j++)shared[24+j]=v[57+j];
        unsigned src143=shared[17]-17u;
        if(src143<16 && shared[16]){
            unsigned q=(v[57+(src143>>2)]>>((src143&3)*4))&15;
            if(shared[28]!=src143 || shared[0]-shared[29]>75 || q>=shared[30]){
                shared[28]=src143;shared[29]=shared[0];shared[30]=q;
            }
        }
        shared[1]=occupied136;shared[0]++;''')
edit('uiwatch137.inc','    if(src>=16)return 0;','''    if(src>=16){
        if(src>=32)return 0;
        volatile u32 *x=(volatile u32 *)0x4689f000u;
        u32 now=T137;
        if(x[0]!=m->stamp){m->deadline=now;m->stamp=x[0];}
        if(now-m->at<60u)return 0;
        unsigned q=x[28]==src-16 && now-m->deadline<112u ? x[30]:0;
        if(q>15)q=0;
        if(q!=m->height){m->peak=q;return 1;}
        m->at=now;
        return 0;
    }''')
edit('draw.inc','    static const u8 order139[]', '''    if(m==8){
        unsigned t=*(volatile u8 *)0x42431a6cu;
        if(t<16){
            volatile u32 *x=(volatile u32 *)0x4689f000u;
            volatile u32 *d=x+16;
            u32 now=*(volatile u32*)0x4058e8d4u;
            unsigned h=(x[24+(t>>2)]>>((t&3)*4))&15;
            if(d[1]!=t+17||d[4]!=x[0])d[5]=now;
            if(x[28]==t && x[30]<=15 && x[30]>h)h=x[30];
            if(now-d[5]>=112u)h=0;
            if(d[1]==t+17 && d[2]<=15 && d[2]>h && now-d[3]<225u){
                unsigned fall=1+(now-d[3])/24u;
                if(h+fall<d[2])h=d[2]-fall;
            }
            d[1]=t+17;d[2]=h;d[3]=now;d[4]=x[0];d[0]=1;
            /* Negative scale, top down. Keep the native TRK/LEV strip intact. */
            line69(c,17,50,5,1,0);
            for(int k=0;k<5;k++)line69(c,17,48-k*9,1,1,0);
            for(unsigned k=0;k<h;k++)line69(c,19,47-3*k,3,2,0);
        }
    }
    static const u8 order139[]''')
