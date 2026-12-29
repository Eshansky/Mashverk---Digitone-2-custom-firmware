from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
groups=[call(0x40059274,i) for i in [0,2,1,3,5,11,12,6,7,8,9,10,4]]
print(groups)
assert groups==[1]*4+[3]*3+[4]*5+[2]
preview=[]
for t,page in [(6,0),(6,1),(9,0),(10,1)]:
 init(t);preview.append(render())
png('HW44',preview,2,5)
for t,page,j,top in [(6,0,3,4),(6,0,7,2),(9,0,2,3),(9,0,3,2),(10,1,8,127)]+[(6,k,8*k+1,127) for k in range(1,5)]:
 init(t)
 for fixed in range(2 if t==6 and page else 1):
  if t==6 and page:words[oid[j-1]]=raw(j-1,fixed)
  seen=set()
  for v in range(top+1):
   words[oid[j]]=raw(j,v)
   p=render()
   seen.add(frozenset(p))
  print(t,page,j,fixed,len(seen),flush=True)
  assert len(seen)==top+1
print('HW44 icons OK')
