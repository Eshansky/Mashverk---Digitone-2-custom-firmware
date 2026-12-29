"""Test the production Control All resolver against the layout each destination shows alone."""
from routes72 import *
from collections import Counter
import csv
types=[0,1,2,3,5,6,7,8,9,10,11,12,13,14]
names=['FM TONE','WAVETONE','FM DRUM','SWARMER','MIDI','PERC','OP-4','WAVE','CHIP','CZ PHASE','WEST','SNARE','METAL','EP-73','KICK']
root=Path('../benchmarks/op4/hw71-isolation' if fwversion=='71' else '../builds/HW74/checks')
def label(rid):
 return name(rd(0x468fffcc+60*rid+48)) if rid else '-'
def typetrack():
 for t,n in enumerate(types):settype(t,n,t%8)
def arm(t):
 select(t)
 assert call(0x4003134e,model,t)==types[t]
def matrix():
 typetrack()
 setup()
 layouts={};rows=[];bad=Counter();tot=Counter()
 for t,n in enumerate(types):
  arm(t)
  count=call(0x400c24d2,n)
  assert count==[4,3,4,1,0,2,6,3,4,5,4,2,2,2,2][n]
  layouts[t]=[syn(n,j) for j in range(count)]
  unique={}
  for j,ids1 in enumerate(layouts[t]):
   renderpage(j)
   for k,rid in enumerate(ids1):
    assert rid==actual(k),(t,n,j,k,rid,actual(k))
    if not rid:continue
    dest=slot(rid)
    assert 25<=dest<=64
    key=(dest,n==6 and j==5)
    assert key not in unique,(t,j,k,key)
    unique[key]=rid
    rows.append([names[n],j+1,'ABCDEFGH'[k],label(rid),rid,dest,'low' if key[1] else ('high' if n==6 and dest in extra_slots else 'word')])
 print('SYN',len(rows),'unique per machine')
 with (root/'layout.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['machine','page','encoder','label','record','slot','field']);w.writerows(rows)
 def check(group,a,b,j,k,rid,exp):
  got=target(b,rid,k)
  tot[group]+=1
  if got!=exp:
   if bad[group]<4:print('mismatch',group,a,b,j,k,rid,got,exp)
   bad[group]+=1
 for a,n in enumerate(types):
  arm(a)
  for j,src in enumerate(layouts[a]):
   renderpage(j)
   for k,rid in enumerate(src):
    if not rid:continue
    for b in range(len(types)):
     exp=layouts[b][j][k] if j<len(layouts[b]) else 0
     check('SYN',a,b,j,k,rid,exp)
 setup(fv,0)
 for a in range(8):
  arm(a)
  assert call(0x400313a6,model,a)==a
  src=filt(a)
  assert [actual(i) for i in range(8)]==src
  for k,rid in enumerate(src):
   if rid:
    for b in range(8):check('FLTR1',a,b,0,k,rid,filt(b)[k])
 # Shared pages must keep the original ID, regardless of filter and synth.
 for j in (4,5,6,13,14,15,16,37,38):
  for a in range(len(types)):
   arm(a)
   for k,rid in enumerate(common(j)):
    if rid:
     for b in range(len(types)):check('shared',a,b,j,k,rid,rid)
 for a in range(len(types)):
  arm(a)
  for k,rid in enumerate(pageids(env['pulse_edit_record'])):
   if rid in (338,334):
    for b in range(len(types)):check('shared',a,b,38,k,rid,rid)
 print('totals',dict(tot),'errors',dict(bad))
 if fwversion=='71':assert bad['SYN']>0 and bad['FLTR1']>0
 else:assert not bad
 print('Matrix complete')
if __name__=='__main__':matrix()
