from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=13;import drum_layout as dr
u.mem_write(kit+52+222,bytes([13]));call(sy['wr_names']);oid=dr.ids[:16];words={id:dr.epraw(j,dr.defaults[3][j]) for j,id in enumerate(oid)}
frames=[]
for page in range(2):
 frames.append(render());default=render()
 for i in range(8):
  locked=[oid[page*8+i]];q=render();locked=[];x=33+26*(i%4);y=27 if i<4 else 0
  assert q^default=={(x+dx,y+dy) for dx in range(-11,12) for dy in range(26)},(page,i)
print('16 EP lock masks PASS')
png('EP49',frames,2,5)
