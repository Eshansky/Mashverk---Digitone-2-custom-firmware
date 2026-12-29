from pathlib import Path
exec(Path(__file__).with_name('pages115.py').read_text().split('images=[]')[0])
print('SysEx',hashlib.sha256(file.read_bytes()).hexdigest())
def paint(machine,pg,vals={},focus=0,locks=[],cpu=False):
 global t,page,words,locked
 t=machine;page=pg
 u.mem_write(kit+52+222,bytes([t]));call(sy['wr_names'])
 words={id:vals.get(i,v)<<8 for i,(id,v) in enumerate(zip(dr.ids,start115[t-16]))}
 locked=[dr.ids[pg*8+i]for i in locks]
 put(sy['smp_knob_at'],rd(0x4058E8D4))
 put(sy['smp_knob_code'],focus)
 put(sy['smp_func_held'],int(cpu))
 return render()
def row(s):
 return [paint(*x) for x in s]
aa=[(16,0,{1:0,2:0,3:0},2),(16,0,{1:127,2:127,3:127,6:51},3),(16,1,{8:0,9:32,10:95,11:127},3),(16,1,{8:127},1,[0,5]),(17,0,{1:62,2:96,3:104,4:28,5:106,6:105,12:99,10:127},3),(17,0,{1:127,2:0,3:127,4:127,5:0,6:127},4,[1,3,6]),(17,1,{i:0 for i in range(8,16)},8),(17,1,{i:127 for i in range(8,16)},4,[4,5]),(17,0,{},0,[],True),(16,0,{},5,[1,2],True)]
png('inspect119',row(aa),2,4)
print('Corner cases rendered')
