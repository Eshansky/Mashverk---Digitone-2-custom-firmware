from pathlib import Path
exec(Path(__file__).with_name('enc127.py').read_text().split('for j in range(24):')[0])
for j in (7,15):
 other=22-j
 writeval(other,6<<8)
 for d in (1,-1):
  a=0 if d>0 else 11
  seen=[a]
  for tick in range(300):
   a=accepted(j,a,d)>>8
   if a!=seen[-1]:seen.append(a)
   if a==(11 if d>0 else 0):break
  print('ANIM',j,'sweep',seen)
  assert seen==list(range(12))[::d] and readval(other)==6<<8
  for _ in range(6):assert delta(j//8,j%8,d)==0 and readval(j)==a<<8
print('PASS both animation selectors range, direction and independence')
