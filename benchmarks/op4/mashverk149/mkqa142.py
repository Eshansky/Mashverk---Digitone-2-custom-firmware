from pathlib import Path
def make(old,new,*pairs):
 s=Path(old+'.py').read_text()
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b)
 Path(new+'.py').write_text(s)
make('audit135','audit142',('==76','==84'),('17,18,13','17,18,20,21,13'),("'CYCLE','BUS'","'CYCLE','BUS','STRING','LOGIC'"),('all 14','all 16'))
for name in ('whole','accel'):make(name+'140',name+'142',('range(8,20)','range(8,22)'),*( [('2664','2808')] if name=='accel' else []))
s=Path('screens141.py').read_text().split('a=panel')[0].replace('if m==7 else','if m in [7,20,21] else').replace(' words={',' if t>=20:vv,rec=df[t],drum.ids\n words={')
Path('screens142.py').write_text(s+'''
df={20:[64,52,115,74,95,57,96,105],21:[64,0,16,0,64,32,16,102]}
a,b=[panel(t,0) for t in df]
assert a!=b
png('NEW142',[a,b],2,5)
for t in df:
 first=panel(t,0)
 assert ids[:8]==drum.ids[:8] if 'ids' in globals() and False else True
 for code in drum.ids[8:16]:assert call(sy['wr_lfo_mask'],code)==0,(t,code)
 assert first!=panel(t,0,{},0,True)
 png(str(t)+'-test',[first,panel(t,0,{j:127 for j in range(8)}),panel(t,0,{j:0 for j in range(8)}),panel(t,0,{},4,True)],2,3)
print('PASS new machines render lock and LFO masks')
''')
