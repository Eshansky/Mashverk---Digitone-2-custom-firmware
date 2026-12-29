from pathlib import Path
exec(Path(__file__).with_name('pages127.py').read_text().split('assert call(sy[\'wr_lfo_mask\'],dr.ids[18])')[0])
import drum_layout as drum
png('CYCLE',images,1,4)
def panel(m,pg,values={},focus=0,lk=False):
 global t,page,words,locked
 t=m;page=pg;u.mem_write(kit+52+222,bytes([t]));call(sy['wr_names'])
 assert call(0x400c24d2,t)==(1 if m==7 else 3),(m,call(0x400c24d2,t))
 desc=call(0x400c24ee,t,page)
 ids=[rd(desc+8+4*k) for k in range(8)]
 print(t,pg,ids)
 if m==17 and pg==2:assert ids==[238,237]+[0]*6,ids
 if m==7:assert ids==[0]*8
 for code in filter(bool,ids):assert call(sy['wr_lfo_mask'],code)==0x1e00,(t,code)
 vv,rec=(dr.initial[:],dr.ids) if t==18 else (list(start115[1])+[64,0],drum.ids+[238,237])
 words={rid:values.get(j,v)<<8 for j,(rid,v) in enumerate(zip(rec,vv))}
 put(sy['smp_knob_at'],rd(0x4058E8D4));put(sy['smp_knob_code'],focus)
 locked=list(filter(bool,ids)) if lk else []
 return render()
a=panel(17,2);b=panel(17,2,{16:119,17:110});assert a!=b
c1=panel(18,2,{18:0});d1=panel(18,2,{18:127});assert c1!=d1
assert panel(18,2,{},0,True)!=c1 and panel(17,2,{},0,True)!=a
png('HW143', [c1,d1,a,b,panel(17,2,{16:15,17:127},1,True),panel(7,0)],2,5)
png('SPECTRAL',[panel(17,j,{16:88,17:96}) for j in range(3)],1,4)
print('PASS new controls and page masks')
