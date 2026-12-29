from pathlib import Path
exec(Path('scripts/kick52_ui.py').read_text().split("for x in range(128):\n j=2")[0])
for j in (1,2,3,4,5,7,9,10,11,12,13,15):
 for x in range(128):
  call(rd(0x468fffcc+60*oid[j]+52),raw(j,x),0x80061000)
  assert string(0x80061000)==str(x),(j,x,string(0x80061000))
  for d in (-1,1):
   assert turn(j,raw(j,x),d)==raw(j,max(0,min(127,x+d)))
print('1536 KICK readouts PASS')
