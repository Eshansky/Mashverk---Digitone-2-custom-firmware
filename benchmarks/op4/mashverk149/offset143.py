from pathlib import Path
def edit(n,a,b):
 f=Path(n);s=f.read_text();assert s.count(a)==1,(n,a);f.write_text(s.replace(a,b))
edit('insert_ui.py','(12,65),(16,-63<<8),(20,63<<8),(24,0)','(12,65),(16,1<<8),(20,127<<8),(24,64<<8)')
edit('insert_ui.py','    if(entry>=350 && entry<=410)','    if(entry==410)return DN2_COMPANION+DN2_COMPANION_STRIDE*49;\\n    if(entry>=350 && entry<=410)')
edit('fix140.py','if(id==350||id==410){','if(id==350){')
edit('fix140.py','id==394||','id==394||id==410||')
edit('filterstep140.py','exp=[0,63] if r==410 else [0,32] if r!=394 else [1,64]','exp=[0,32] if r not in (394,410) else [1,64]')
edit('spread140c.py','''        if(a){
            int v143=(short)*lane;
            spread140[i]=(v143>16128?63:v143< -16128?-63:v143>>8)&127;
        }''','''        /* Live and lock values use unsigned Q8.8 like PAN. Zero is reserved
           for empty/unassigned tracks. Center it before the link conversion. */
        if(a && *lane && *lane<=32512){
            int v143=(*lane>>8)-64;
            spread140[i]=(v143< -63?-63:v143)&127;
        }''')
edit('spread140c.py','bus139[150]=bus139[151]=0;', 'bus139[150]=64;bus139[151]=0;')
edit('spread140c.py','bus139[150]=s[239]==0xb3?((q^64)-64):(q>63?63:q);','bus139[150]=s[239]==0xb3?(q?q:64):64+(q>>1);')
edit('spread140c.py','if(depth&&(depth<64||depth>=193))','if(depth&&depth!=64&&depth<=127)')
edit('flt123.inc','int v=(short)((Get)0x4006538e)(view,410,&lock);','int raw=((Get)0x4006538e)(view,410,&lock)&65535;\n            int v=raw?raw-16384:0;')
edit('uispr143.py','(t<<8)&0xffffffff','((t+64)<<8)&0xffffffff')
edit('uispr143.py','v==(t<<8)&65535','v==((t+64)<<8)&65535')
edit('spreadcf143.py','(-32 if t<8 else 32)','(32 if t<8 else 96)') if False else None
p=Path('spreadcf143.py');s=p.read_text().replace('(-32 if t<8 else 32)','(32 if t<8 else 96)').replace('(-63*256)&65535','256').replace('[63*256]','[127*256]').replace('[0]*16','[64*256]*16').replace('((z>>8)&127)','(((z>>8)-64)&127)');p.write_text(s)
edit('sprkit143.py','((i+n*16)%127-63)&255','(i+n*16)%127+1')
edit('sprkit143.py','+150)==0','+150)==16384')
edit('sprlocks143.py','((((j+7*t+k)%127)-63)&255)<<8','((j+7*t+k)%127+1)<<8')
