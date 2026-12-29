from names import *
import names,hashlib
from unicorn import UC_HOOK_MEM_WRITE
assert file.is_file()
print('Candidate',hashlib.sha256(file.read_bytes()).hexdigest())
names.pages111()
writes=[]
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,access,addr,size,value,_:writes.append(addr),begin=0x46860000,end=ss['_end']-1)
u.hook_add(UC_HOOK_MEM_WRITE,lambda uc,access,addr,size,value,_:writes.append(addr),begin=0x47000000,end=0x47c7ffff)
tmp=0x80065500
def label(n):
 u.mem_write(tmp,b'X'*68)
 nbytes=call(sy['name110'],n,tmp)
 assert nbytes<=63 and u.mem_read(tmp+nbytes,2)==b'\0X'
 return bytes(u.mem_read(tmp,nbytes))
def clip(p,row):
 return {(x,b)for x,b in p if (b<27)==bool(row)}
def centername(p,row):
 return {(x,b-27*(1-row)) for x,b in clip(p,row) if 43<=x<=98 and b%27>=11}
names.locked=[]
put(sy['smp_knob_code'],0)
names.page=0
before=render()
for j in range(1,65):slot(j,'Pad %02d'%j if j%7 else '')
for i in (0,1):
 k=1+i*4
 other=clip(render(),1-i)
 for n in range(1,65):
  a=[]
  for z in (63+n,64-n):
   words[oid[k]]=z<<8
   event(k+1,1,True);p=render()
   assert clip(p,1-i)==other
   assert label(n)==('Pad %02d'%n if n%7 else '- EMPTY -').encode()
   assert centername(p,i)
   a.append(p)
  assert a[0]!=a[1] and centername(a[0],i)==centername(a[1],i)
  names.locked=[oid[k]];q=render()
  assert len(a[1]^q)==58*26
  names.locked=[]
print('256 signed selections, both fixed rows, local lock inversion, direct/reverse views and empty slots PASS')
for n in range(1,64):
 z=(('g.%l_I@w#f'*10)[:n])
 slot(1,z);slot(2,'Ш'*min(n,31))
 words[oid[1]]=64<<8;words[oid[5]]=65<<8
 assert label(1)==z.encode()
 p=render()
 assert all(19<=x<=124 and 0<=b<=53 for x,b in p)
print('Names 1..63 bytes, max-width Cyrillic and edge glyphs, 128x64 work area PASS')
put(ss['mutating'],1);assert label(4)==b'UPDATING'
put(ss['mutating'],0)
for state,label0 in [(0,b'BANK OFF'),(4,b'BANK ERROR'),(3,b'Pad 04'),(2,b'Pad 04')]:
 put(ss['phase'],state);assert label(4)==label0
slot(4,'Kick',0);assert label(4)==b'LOADING'
slot(4,'');assert label(4)==b'- EMPTY -'
print('Bank states, pending, deleted and stale name suppression PASS')
for page,indices in ((0,(0,1,3,4,5,6)),(1,(8,2,10,11,9,7))):
 names.page=page
 for k in indices:
  for z in [0,1,63,64,65,126,127]:
   words[oid[k]]=z<<8
   event(2,1);event(2,9);p=render();event(2,16)
   event(17,1);q=render();event(17,0)
   assert p and q
assert not writes
names.page=1;put(sy['smp_knob_code'],0)
words[oid[2]]=23<<8; words[oid[7]]=84<<8
a=render()
for j in [0,1,3,4,5,6]:words[oid[j]]=127<<8
assert render()==a
words[oid[2]]=108<<8
diff=render()^a
assert diff and all(x>=99 and yy>=27 for x,yy in diff)
b=render();words[oid[7]]=0
diff=render()^b
assert diff and all(x>=99 and yy<27 for x,yy in diff)
print('Second page D/H isolation, SYN hold, FUNC meter, no writes to sample or receiver areas PASS')
