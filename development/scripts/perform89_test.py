"""Replay OS gestures in the packaged OS, verify transport, dump OLED bytes."""
from pathlib import Path
src89=Path('scripts/live81_ui.py').read_text().replace('HW81','HW89')
src89=src89.replace('for k in range(1,9):\n lo,hi','for k in range(1,8):\n lo,hi').replace('if k<=5 else','if k<=7 else')
src89=src89.replace('77,0,0,0]','77,0,0,4]').replace('not any(val(i) for i in range(1,9))','not any(val(i) for i in range(1,8)) and val(8)==4')
exec(src89)
rend=Path('scripts/perf81_render.py').read_text()
exec(rend[rend.index('screen=0x44040000'):rend.index('clock(0xffffff00)')])
openclose()
assert rd(state)==1 and val(8)==4
def home():
 assert key(12)
 assert [val(j) for j in range(1,9)]==[0]*7+[4]
def move_h(v):
 while val(8)!=v:
  old=val(8)
  inc=1 if v>old else -1
  assert turn(8,inc*32)
  assert val(8)==old+inc
home()
for j in range(2):
 for h in range(11):
  move_h(h)
  display()
 assert turn(8,1) and val(8)==10
 move_h(0)
 assert turn(8,-80) and val(8)==0
 func(1);turn(8,5);func(0);assert val(8)==4
for n in (6,7):
 home()
 for i in range(128):
  if i:assert turn(n,1)
  assert val(n)==i
  display()
assert turn(5,1) and val(5)==1 and val(7)==0
assert turn(7,22) and val(5)==0 and val(7)==41
print('Bounds, fine control, all density values, FTIM, mutual exclusion PASS')
home()
clock(6000)
hw(F+216,14400)
draw('home')
frames=[display()]
for k in (6,7,8):
 for j in range(1,17 if k!=8 else 7):
  if k==8:move_h(4+j)
  else:setpos(k-1,round(j*127/16))
  frames.append(display())
  if (k==8 and j==5) or (k!=8 and j==10):draw('active'+str(k))
 clock(6000+2000*(k-5));poll();frames.append(display())
draw('density')
home()
setpos(5,64);setpos(6,100);move_h(7)
clock(20000);poll();draw('selected');frames.append(display())
(dest/'oled.raw').write_bytes(b''.join(frames))
home()
put(0x42c5a918,1);u.mem_write(0x42c5a9d8,b'\x02');u.mem_write(0x42c5a91e,bytes(1))
def step(k,d,f,h=4,bpm=120):
 put(state+40,d,f,h)
 hw(0x42c5a920,k);hw(F+216,bpm*120)
 a,b,g,e=[msg(256) for _ in range(4)]
 assert a>>12==6 and g>>12==7 and a&b&g&e&256,(a,b,g,e)
 assert (b,e)==(0x457f,0x457f),(hex(b),hex(e))
 assert bool(g&1024)==bool(f)
 return bool(g&512),bool(g&2048),(g&255)*256+(a&255)
for amt,t in zip((16,32,48,64,80,96,112,127),(1,2,4,8,10,12,14,15)):
 rows=[step(i,amt,amt) for i in range(16)]
 assert rows[0]==(False,False,6000)
 cuts,stutters=([i+1 for i,r in enumerate(rows) if r[h]] for h in (0,1))
 assert len(cuts)==len(stutters)==t
 if t==1:assert cuts==[16] and stutters==[15]
 print(amt,cuts,stutters)
for bpm in (30,60,90,120,140,175,300,400):
 for h,rates in enumerate([2,3,4,6,8,12,16,24,32,64,None]):
  for k in (0,1,2,3):
   rate=rates or (4,4,8,16)[k]
   assert step(k,0,127,h,bpm)[2]==min(65472,int(5760000/(bpm*rate)+.5))
assert step(15,8,0)[0]
u.mem_write(0x42c5a91e,bytes([4]));assert not step(15,8,0)[0]
home();assert msg(256)==0x457f
openclose()
print('All 11 times at 8 BPM settings, fractional step windows and restore PASS')
