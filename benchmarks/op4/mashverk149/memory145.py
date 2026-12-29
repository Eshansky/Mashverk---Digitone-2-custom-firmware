from kernel import *
d=(p.parent/'wt144/final7.bin').read_bytes()
for h in bs.walk(d).blocks:
 if h.target<0x2009c400 and h.target+h.count>0x20070000:print(hex(h.target),h.count,hex(h.target+h.count))
for prefix in [0x2008,0x2009]:
 import collections
 counts=collections.Counter()
 for h in bs.walk(d).blocks:
  if h.flags or not h.count:continue
  raw=bs.read_span(d,h.target,h.count)
  for j in range(0,len(raw)-6,2):
   if raw[j:j+2]==struct.pack('<H',prefix):counts[raw[j+3]]+=1
 print(hex(prefix),[(hex(k),n)for k,n in counts.items() if n>1][:60])
