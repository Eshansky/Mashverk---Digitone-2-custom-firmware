from lab97 import *
exec((y/'gridtest146.py').read_text().split('for m in (0,1,2,3,4,5,6,7,8):')[0])
def lim(m,k):
 if not m:return 1 if k==4 else 7 if k==7 else 127
 if m==1:return 126 if not k else 1 if k==1 else 127
 if (m==3 and k in [4,5]) or (m==7 and k==4):return 1
 return 127
count=0
for m in [0,1,2,3,4,5,6,7,8]:
 select(m);idrow=ids();base=row(snd)
 held(2,99)
 for k,id0 in enumerate(idrow):
  if not id0:continue
  for d,expected in [(-24,0),(24,lim(m,k)),(-24,0)]:
   for j in range(64):
    turn(k+1,d)
    if val(k)==((m<<8)|expected):break
   else:raise AssertionError((m,k,d,expected,val(k)))
   assert val(k)==val(k,99) and row(snd)==base
  key(41+k,1);key(41+k,0)
  count+=1
 print('machine',m,'ok',count)
assert count==57
print('PASS 57 encoders, both endpoints and reversal, no wrap or kit change')
select(2);held(2);edit(0,1)
old=val(0)
assert old>>8==2
select(7);held(2)
for e in [1,0]:key(41,e)
assert val(0)==old
edit(0,-1);assert val(0)>>8==7 and val(0,99)==65535
select(2);held(2);edit(1,1)
assert val(1)>>8==2 and val(0)>>8==7
print('PASS dormant locks, intentional replacement, two effects on a single step')
