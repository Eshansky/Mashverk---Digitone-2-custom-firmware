from pathlib import Path
source=Path(__file__).with_name("panel111.py").read_text()
exec(source[:source.index('for t in range(16):')])
for t in range(16):
 settype(t,16+(t&1))
 for j in dr.slots[:16]:half(cell(t,j),64<<8)
select(0)
rows=[syn(16,i) for i in range(2)]
assert rows==[dr.ids[:8],dr.ids[8:16]]
for page in range(2):
 renderpage(page)
 for j,rid in enumerate(rows[page]):
  assert actual(j)==rid
  assert target(1,rid,j)==rid,(page,j,target(1,rid,j),rid)
exec(source[source.index('def cycle('):source.index('for t in range(16):',source.index('def cycle('))])
for t in range(16):
 for page in range(2):
  for k in range(8):
   for d in (6,-6):
    for i in range(12):
     x,q,v=cycle(t,page,k,d)
     if q:break
    assert q and d*(v-x)>0,(t,page,k,d,x,q,v)
print('Stock SYN dispatch 16 tracks x 16 controls in both directions. All 512 local, no cross-writes PASS')
