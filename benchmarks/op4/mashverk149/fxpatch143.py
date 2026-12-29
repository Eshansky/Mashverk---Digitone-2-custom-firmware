"""Assemble only the audited DSP regions against the exact HW142 input."""
from kernel import *
import sys
sys.path.insert(1,str(p.parent/'opt124d'))
import filter131 as ac, inserts124 as ins, spread140d as sp
import acid143, dubfx143
def apply(img):
 loc.p=p
 bank,=[a+b.index(ac.l.bank) for a,b in bs.load_regions(img) if ac.l.bank in b]
 patches={}
 def change(a,old,new,cap):
  assert len(new)<=cap,(hex(a),len(new),cap)
  orig=bs.read_span(img,a,len(old));assert old==orig,(hex(a),len(old))
  assert a not in patches
  patches[a]=(old,new)
  print('exact base',hex(a),'bytes',len(old),'->',len(new))
 change(ac.FILTER,ac.code(bank),acid143.code(bank),4096)
 change(ins.DUB,ins.effect(True,0xbed4d3),dubfx143.effect(True,0xbed4d3),4096)
 import stereo143
 stereo143.install143(change,img)
 dst=bytearray();changed=[]
 for h in bs.walk(img).blocks:
  a=h.target
  if a in patches:
   assert not h.flags and not h.argument
   prev,new=patches[a]
   assert h.count==(len(prev)+31)//32*32 and bs.read_span(img,a,h.count)==prev.ljust(h.count,b'\0')
   dst+=bs.block(a,new+bytes(-len(new)%32));changed.append(a)
  else:dst+=img[h.offset:h.end]
 assert sorted(changed)==sorted(patches)
 out=D._finish(dst)
 def unchanged(x):return [x[h.offset:h.end] for h in bs.walk(x).blocks if h.target not in patches]
 assert unchanged(out)==unchanged(img) and bs.walk(img).entry_point==bs.walk(out).entry_point
 for a,(_,v) in patches.items():
  assert bs.read_span(out,a,len(v))==v
  assert all(h.target==a or h.target+h.count<=a or h.target>=a+len(v)+(-len(v)%32) for h in bs.walk(out).blocks)
 assert len(out)<1048576
 return out
