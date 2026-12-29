"""Forward/reverse slot IDs for the modulation destinations. Check that the
three LFO banks and voice parameter frames remain independent."""
from matrix72 import *
from collections import Counter
import csv
counts=Counter()
def setupmaps():
 # allocate the loader's disposable MIDI vectors outside the live kit
 u.mem_write(0x401aede8,bytes.fromhex('203c800aaaa04e75'))
 call(0x400dc4d0)
def check():
 setupmaps()
 typetrack()
 refs={}
 for t,n in enumerate(types):
  arm(t)
  src=sum([syn(n,i) for i in range(call(0x400c24d2,n)) if n!=6 or i<5],[])
  for rid in src:
   if not rid:continue
   j=slot(rid)
   real=call(0x400dc02a,j,n,0)
   assert real and slot(real)==j,(n,rid,j,real)
   if n>=5:assert real==rid,(n,j,rid,real)
   counts['SYN reverse']+=1
  for f in range(8):
   for r in filt(f)+common(13):
    if not r:continue
    j=slot(r)
    real=call(0x400dc02a,j,n,f)
    assert real and slot(real)==j,(n,f,r,j,real)
    if f in (6,7):assert r==real,(n,f,r,j,real)
    counts['FLTR reverse']+=1
 for n in (4,5,6,13,14,15,16,37,38):
  rowids=[r for r in common(n) if r]
  slotset={slot(j) for j in rowids}
  assert len(slotset)==len(rowids)
  for other,seen in refs.items():
   if {n,other}!={14,15}:assert not slotset&seen,(n,other)
  refs[n]=slotset
 assert set.union(*(refs[i] for i in (4,5,6)))==set(range(1,25))
 assert set.union(*(refs[i] for i in (37,38))).issubset(set(range(101,117)))
 assert {slot(i) for j in (29,30,31,32,33) for i in common(j)}==set(range(25,65))
 for t in range(16):
  half(kit+23770,1<<t)
  assert all(param(rid,t)==model+16964+8*t for rid in range(160,200))
  half(kit+23770,0)
 # Contact each destination on the SNARE and WAVE independently on each LFO.
 u.mem_write(0x80004000,bytes.fromhex('a93c000000204e75'))
 call(0x80004000)
 buf=0x80034000
 for inst in (11,7):
  select(types.index(inst))
  dests=[slot(r) for j in range(call(0x400c24d2,inst)) for r in syn(inst,j) if r]
  for k in range(3):
   for dst in dests:
    u.mem_write(buf,bytes(4096))
    u.mem_write(buf+34+2*25,b'\x40\0'*40)
    u.mem_write(buf+36+16*k,struct.pack('>8H',0x7000,0x100,0x4000,dst<<8,0x100,0,0,0x5000))
    call(0x40137726,buf,0x10000,65535,65535,0x80030000,0x80030100,0)
    changed=[x for x in range(25,65) if word(buf+34+2*x)!=16384]
    assert changed==[dst],(inst,k,dst,changed)
    counts['LFO single target']+=1
 print(counts)
 print('Destination roundtrip, LFO and MIDI separation PASS')
if __name__=='__main__':check()
