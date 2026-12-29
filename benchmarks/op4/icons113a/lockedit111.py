from pathlib import Path
code=Path(__file__).with_name('encoder111.py').read_text()
exec(code[:code.index('for x in [0,1,60')])
print('Candidate',hashlib.sha256(file.read_bytes()).hexdigest())
orig_sound=snd
src=(y.parent/'insert105/plock_next.py').read_text()
exec(src[src.index('assert (y/'):src.index('ids=[')])
tmp=0x80081000;lst=0x80090000
clear(tab);use(tab)
for j in (1,5):
 writeval=lambda x:None
 u.mem_write(orig_sound+20+2*slots[j],struct.pack('>H',72<<8))
 for step in range(8):
  value=[64,0,127,63,99,29,124,2][step]
  assert write(0,step,slots[j],value<<8)
  for k,d in [(j,1),(j+1,1),(j,1),(j+1,-1),(j,-1),(j,-1),(j+1,1)]:
   lock=read(0,step,slots[j]);assert lock==value<<8
   q=turn111(0,k,d)
   n=value-63 if value>=64 else 64-value
   rev=value<64
   if k==j:n=min(64,max(1,n+d))
   else:rev=d>0
   value=64-n if rev else 63+n
   assert q==value<<8,(q,value)
   assert write(0,step,slots[j],q)
   assert readval(j)==72<<8
ref=[[read(0,s,slots[j]) for s in range(8)] for j in (1,5)]
clear(back);u.mem_write(tmp,bytes(26000));call(0x400de718,tmp,tab);call(0x400de51e,back,tmp);use(back)
assert ref==[[read(0,s,slots[j]) for s in range(8)] for j in (1,5)]
for s in range(8):
 assert dict(locklist(0,s))=={slots[1]:ref[0][s],slots[5]:ref[1][s]}
print('Step values independent of base sound, direction shares the selector lock, native pool roundtrip and list PASS')
