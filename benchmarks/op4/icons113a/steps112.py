src1=Path if False else __import__('pathlib').Path(__file__).with_name('panel111.py').read_text()
exec(src1[:src1.index('for t in range(16):\n for k in (1,5)')])
for t in range(16):
 for k,j,top in [(4,10,2),(5,11,15)]:
  p=cell(t,dr.slots[j])
  half(p,0);tag=0
  for d in [1,30,1,5]*5+[-1,-5,-1,-30]*5:
   x,q,v=cycle(t,1,k,d)
   tag=max(0,min(top,tag+(1 if d>0 else -1)))
   got=((v>>8)+32)//64 if k==4 else v>>11
   assert got==tag,(t,k,d,x,q,v,got,tag)
print('16 tracks, MODE and RATE: one step per event, slow and fast, endpoints clamp, no cross-writes PASS')
