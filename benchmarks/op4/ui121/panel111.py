from lab107 import *
import drum_layout as dr
print(file,hashlib.sha256(file.read_bytes()).hexdigest())
src=Path('scripts/routes72.py').read_text()
sy=json.loads((y/'cf/hw41/symbols.json').read_text())
for a in (0x42430000,0x44640000,0x44500000,0x40290000):
 u.mem_write(a,(y/'fresh'/('%08x.bin'%a)).read_bytes())
exec(src[src.index('def half('):src.index("if __name__")])
setting=owner+324440
put(setting,vt+8000);put(vt+8104,vt+8128);const(vt+8128)
msg=0x80073000
src=Path(__file__).with_name('encoder111.py').read_text()
exec(src[src.index('def delta('):src.index('def turn111(')])
for t in range(16):
 settype(t,15)
 for j in dr.slots[:12]:half(cell(t,j),64<<8)
select(0)
rows=[syn(15,i) for i in range(2)]
assert rows==[[207,212,212,252,253,254,254,255],[257,0,0,245,260,261,258,256]],rows
for i in range(2):
 renderpage(i)
 for j,rid in enumerate(rows[i]):
  assert actual(j)==rid,(i,j,actual(j),rid)
  if rid:assert target(2,rid,j)==rid,(i,j,rid,target(2,rid,j))
print('On-screen native mapping, inactive TWIN destination, 2 blank positions PASS')
def cycle(t,page,k,d):
 select(t);renderpage(page)
 rid=actual(k)
 cur=cell(t,slot(rid))
 before=bytes(u.mem_read(kit,16*1163+52))
 x=word(cur)
 q=delta(page,k,d)
 if q:normal(rid,q)
 after=bytes(u.mem_read(kit,len(before)))
 off=cur-kit
 assert before[:off]==after[:off] and before[off+2:]==after[off+2:],(t,page,k)
 return x,q,word(cur)
for t in range(16):
 for k in (1,5):
  for rev in (False,True):
   half(cell(t,dr.slots[k]),(63 if rev else 64)<<8)
   for d in (1,1,30,-1,-30,-30,-1):
    x,q,v=cycle(t,0,k,d)
    n=64-(x>>8) if rev else (x>>8)-63
    n=max(1,min(64,n+min(3,max(-3,d))))
    assert v==(64-n if rev else n+63)<<8,(t,k,d,x,q,v)
   for d in (+1,+1,-1,-1):
    x,q,v=cycle(t,0,k+1,d)
    assert v==(63 if d>0 else 64)<<8,(t,k,d,x,q,v)
 for page,k in [(0,0),(0,3),(0,4),(0,7),(1,0),(1,3),(1,4),(1,5),(1,6),(1,7)]:
  for count in range(12):
   x,q,v=cycle(t,page,k,6)
   if q:break
  assert v>x,(t,page,k,x,q,v)
  for count in range(12):
   x,q,v=cycle(t,page,k,-6)
   if q:break
  assert v<x,(t,page,k,x,q,v)
print('Stock SYN vtable, selection, GET_VALUE, step and commit. 16 tracks, both pages, no cross-writes PASS')
# Destination vector contains each legacy ID once despite two views of SMPs
select(0)
dest=[];mask_addr=rd(0x40039572)
for sl in range(25,65):
 rid=call(0x400dc02a,sl,15,0)
 if call(mask_addr,rid)&0x1e00==0x1e00:dest.append(rid)
assert sorted(dest)==sorted(dr.ids[:12]),dest
print('LFO and Mod Envelope whitelist: twelve destinations, no alias duplicates PASS')
