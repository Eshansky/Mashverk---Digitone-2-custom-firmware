from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
sample=[];matrix=[]
for t,pages in [(7,3),(9,5),(10,2),(11,2),(8,2)]:
 init(t)
 for page in range(pages):
  p=render()
  assert all(y in range(1,8) or 10<=y<=42 or 46<=y<=52 for x,y in p),(t,page)
  if page==0 or t==8:sample.append(p)
  matrix.append(p)
  for i in range(8):
   if (t==10 and not page and i==7) or (t==7 and page==2 and i>=6):continue
   put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058e8d4))
   q=render()
   assert q!=p and all(abs(x-(33+26*(i%4)))<=12 and 0<=y-(46 if i<4 else 1)<7 for x,y in p^q),(t,page,i)
   put(sy['smp_knob_at'],(rd(0x4058e8d4)-1501)&0xffffffff)
   assert render()==p
   put(sy['smp_knob_code'],0)
png('center',matrix,2,3)
print('14 center layouts and temporary value labels OK',flush=True)
t=8
init(t)
def setval(j,v):words[oid[j]]=raw(j,v)
page=2
setval(16,64);setval(17,58);setval(19,3)
cases=[]
for d in range(4):
 setval(21,d)
 for n in range(1,64):
  setval(18,n+64)
  frame=render()
  for i,sign in enumerate([0,-1,1]):
   x=33+26*i
   rows=[y for a,y in frame if a==x+2 and y>=35]
   assert rows and (max(rows)+min(rows)-86)*sign>0 if sign else (max(rows)+min(rows)==86),(i,d,n,rows)
  if n==3:cases.append(frame)
assert len({frozenset((x,y) for x,y in p if y>=35) for p in cases})==1
sample.append(cases[0])
for length in range(4):
 setval(19,length)
 p=render()
 for i in range(3):
  assert any(x==35+26*i and y>=35 for x,y in p)==(i<length)
print('4 lengths, 252 positive C cases A=0 B=-6, all directions OK',flush=True)
page=3
macro=[]
for dest in range(5):
 setval(28,dest)
 for j,v in enumerate([0,40,82,127]):setval(24+j,v)
 p=render()
 macro.append(p)
 if dest==1:sample.append(p)
assert macro[1]!=macro[2] and {(x,y) for x,y in macro[1] if y>=35}=={(x,y) for x,y in macro[2] if y>=35}
png('chip', [cases[0]]+macro,2,3)
png('examples27',sample,2,3)
print('5 MACRO targets OK')
