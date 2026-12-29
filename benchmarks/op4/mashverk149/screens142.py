from pathlib import Path
exec(Path(__file__).with_name('pages127.py').read_text().split('assert call(sy[\'wr_lfo_mask\'],dr.ids[18])')[0])
import drum_layout as drum
png('CYCLE',images,1,4)
def panel(m,pg,values={},focus=0,lk=False):
 global t,page,words,locked
 t=m;page=pg;u.mem_write(kit+52+222,bytes([t]));call(sy['wr_names'])
 assert call(0x400c24d2,t)==(1 if m in [7,20,21] else 3),(m,call(0x400c24d2,t))
 desc=call(0x400c24ee,t,page)
 ids=[rd(desc+8+4*k) for k in range(8)]
 assert ids==drum.ids[:8],ids
 print(t,pg,ids)
 if m==17 and pg==2:assert ids==[238,237]+[0]*6,ids
 if m==7:assert ids==[0]*8
 for code in filter(bool,ids):assert call(sy['wr_lfo_mask'],code)==0x1e00,(t,code)
 vv,rec=(dr.initial[:],dr.ids) if t==18 else (list(start115[1])+[64,0],drum.ids+[238,237])
 if t>=20:vv,rec=df[t],drum.ids
 words={rid:values.get(j,v)<<8 for j,(rid,v) in enumerate(zip(rec,vv))}
 put(sy['smp_knob_at'],rd(0x4058E8D4));put(sy['smp_knob_code'],focus)
 locked=list(filter(bool,ids)) if lk else []
 return render()

df={20:[64,52,115,74,95,57,96,105],21:[64,0,16,0,64,32,16,102]}
a,b=[panel(t,0) for t in df]
assert a!=b
png('NEW142',[a,b],2,5)
for t in df:
 first=panel(t,0)

 for code in drum.ids[8:16]:assert call(sy['wr_lfo_mask'],code)==0,(t,code)
 assert first!=panel(t,0,{},0,True)
 png(str(t)+'-test',[first,panel(t,0,{j:127 for j in range(8)}),panel(t,0,{j:0 for j in range(8)}),panel(t,0,{},4,True)],2,3)
print('PASS new machines render lock and LFO masks')
