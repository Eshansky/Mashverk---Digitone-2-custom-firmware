from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=5
u.mem_write(kit+52+222,bytes([5]))
locked=[]
images=[]
for page in range(2):
 desc=call(0x400c24ee,5,page)
 ids5=[rd(desc+8+4*j) for j in range(8)]
 words={id:0x4000 for id in ids5}
 words[252]=0
 p=render()
 for i,id in enumerate(ids5):
  locked=[id]
  q=render()
  x=33+26*(i%4);y=27 if i<4 else 0
  assert p^q=={(x+dx,y+dy) for dx in range(-11,12) for dy in range(26)},(page,i)
 locked=[]
 images.append(p)
 put(sy['smp_func_held'],1)
 prev=pixels(sy['wr_page_draw'])
 assert prev!=p and all(22<=x<=44 and 27<=y<=33 for x,y in prev^p)
 images.append(prev)
 put(sy['smp_func_held'],0)
 assert p==render()
png('trx_func',images,2,3)
print('TRX BD both pages all 16 locks, FUNC and return OK')
