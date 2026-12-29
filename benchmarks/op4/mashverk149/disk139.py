from pathlib import Path
exec(Path(__file__).with_name('seq139.py').read_text().split("print('Active'")[0])
select=call(read(read(app+48)+40),app+48)
# Use a populated factory track and real RAM -> serialized -> RAM converters.
w(select+8,1,4)
assert read(0x42431a6c,1)==1
tr=seq+1701;hd=seq+76368+256
def table(addr):
 r=[];start=addr+1701
 for st in range(128):
  n=read(addr+76368+256+st*2,2)
  a=[]
  while n!=65535:
   ptr=addr+27216+6*n
   assert mem(ptr,2)==bytes([1,st]),(n,st,mem(ptr,6))
   a.append(mem(ptr+2,4));n=read(addr+80464+2*n,2)
  r.append((read(start+2*st,2),sorted(a),mem(addr+120128+128+st,1)))
 return r
raw=0x41400000
test=0x41420000
for n in (1,0,2,3,4,5,6,7,8):
 run(n)
 a=table(seq)
 call(0x400de7a8,raw,seq,0)
 assert call(0x400de616,test,raw,0)&255
 b=table(test)
 assert a==b, (n,[(j,i,k)for j,(i,k)in enumerate(zip(a,b)) if i!=k][:3])
 print('operation',n,'notes',sum(len(z[1])for z in b))
print('PASS OS save and reload all nine transformations, 128 steps')
