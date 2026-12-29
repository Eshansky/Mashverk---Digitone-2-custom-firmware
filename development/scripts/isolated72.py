"""One write at a time, via firmware owner lookup. Compare all 16 sounds, kit FX,
and all 20 extended words on every track. Also test real single & group turns."""
from matrix72 import *
from random import Random
from collections import Counter
rng=Random(72)
counts=Counter()
def snapshot():return u.mem_read(kit,23921)
def extval(i,k):return call(env['ext_get'],sound(i),k)&65535
def extmap():return [[extval(t,k) for k in range(20)] for t in range(16)]
def delta(a,b):
 return [(j,x,y) for j,(x,y) in enumerate(zip(a,b)) if x!=y][:8]
def exercise(t,n,rid,kind,index,encoder):
 g,d,lo,hi=rowinfo(rid)
 assert slot(rid)==d
 p=param(rid,t)
 assert p==ps(t),(rid,p,ps(t))
 key=(t,n,rid,kind,index,encoder,d)
 a=cell(t,d)
 assert 1<=d<=116 and d not in (65,100)
 isext=d>100
 if n==6 and kind=='SYN' and d in extra_slots:
  a+=int(index==5);width=1
 else:width=2
 for value in (hi,lo):
  if n==6 and kind=='SYN' and index==5:value=((7 if encoder<4 else 77)<<8) if value else 0
  b=snapshot()
  if isext:
   k=d-101 if d!=114 else 16
   x=extval(t,k)
  before=call(0x4003713c,p,rid)
  call(0x40037b74,p,rid,value,t,0,1,1)
  after=call(0x4003713c,p,rid)
  cur=snapshot()
  if isext:
   y=extval(t,k)
   assert cur==b,(key,delta(cur,b))
   assert y!=x or before==after,key
   if d==114:assert ((x^y)&~7)==0
   ext_expected[t][k]=y
  else:
   off=a-kit
   b[off:off+width]=cur[off:off+width]
   assert b==cur,(key,delta(cur,b))
  counts[kind]+=1
def run():
 global ext_expected
 u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(0x400c9dec,0x400c9e3e,count=100)
 assert common(17)[6]==332
 for t in range(16):
  for j in range(1,100):half(cell(t,j),rng.randrange(128)<<8)
  for j in range(20):call(env['ext_set'],sound(t),j,extval(t,j))
 ext_expected=extmap()
 # All machine types in all positions. All filter types twice per position.
 for offset in range(16):
  for t in range(16):settype(t,types[(t+offset)%14],(3*t+offset)%8)
  for t in range(16):
   n=types[(t+offset)%14];f=(3*t+offset)%8
   select(t)
   for j in range(call(0x400c24d2,n)):
    for i,rid in enumerate(syn(n,j)):
     if rid:exercise(t,n,rid,'SYN',j,i)
   for i,rid in enumerate(filt(f)):
    if rid:exercise(t,n,rid,'FLTR1',f,i)
   if offset==0:
    for j in (4,5,6,13,14,15,16,37,38):
     for i,rid in enumerate(common(j)):
      if rid:exercise(t,n,rid,'page'+str(j),j,i)
    # Include the two controls that are only visible in the editor.
    for i,rid in enumerate(pageids(env['pulse_edit_record'])):
     if rid in (338,334):exercise(t,n,rid,'page38',38,i)
    assert ext_expected==extmap(),('extended',t)
  print('rotation',offset,sum(counts.values()),flush=True)
 assert ext_expected==extmap()
 select(0)
 holder=0x80054000
 put(holder,holder+16);put(holder+56,holder+92);const(holder+92,kit+18660)
 put(holder+32,holder+104);const(holder+104)
 fx=param(332,0)
 put(fx,0x401db884,holder,0,0,holder)
 for rid in list(range(105,160))+[332]:
  g,d,lo,hi=rowinfo(rid)
  if not 16<=g<=21:continue
  assert param(rid,1)==param(rid,15)==fx
  # The stock dual mono switch intentionally links the two inputs when disabled.
  for value in ([hi] if rid==148 else [hi,lo]):
   before=snapshot()
   call(0x40037d86,fx,rid,value,16,0,1,1)
   cur=snapshot()
   off=18660+2*d
   before[off:off+2]=cur[off:off+2]
   assert before==cur,(rid,delta(before,cur))
   assert word(kit+off)==value&65535,(rid,word(kit+off),value)
   counts['global FX']+=1
 assert ext_expected==extmap()
 print(dict(counts))
 print(sum(counts.values()),'individual writes PASS')
if __name__=='__main__':run()
