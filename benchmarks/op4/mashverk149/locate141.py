from inspect141 import *
from dnfw.perc.dsl import Prog
import hw50_dsp as hw,op4_dsp as op,wave_dsp as wd,fast81,re, wave_osc2
from op4_native import assemble
print('BANK at',hex(D.dm_to_load(wd.BANK)))
for h in bs.walk(fw).blocks:
 if h.target<=D.dm_to_load(wd.BANK)<h.target+h.count or 0x200c0000<=h.target<0x200d2000:print('BLOCK',hex(h.target),h.count,h.flags)
L=live.layout(sin=fast81.SINE);L.T['exp2']=fast81.EXP
g=Prog(prefix='find',fast=True)
hw.kernel(g,'WAVE',wd.wave,L,op.base,fast81.SINE,1.)
s=g.text()
print(s[:155],s[-160:])
print('subs',[l for l in s.splitlines()if 'sub_' in l][:3])
print('west',wv.ids,wv.slots)
print('len',len(wave_osc2.expand(Path('scripts/wave_bank.bin').read_bytes())))
def layout(pc):
 block=re.sub(r'JUMP 0x0; +// -> wr_find_sub_\w+\.',r'JUMP 0xbe88d1;',s)
 sec='.SECTION/PM seg_pmco;\n.GLOBAL wr_a.;\nwr_a.:\n'+block+'\n.wr_a..end:\n      .type wr_a.,STT_FUNC;\n'
 _,raw,off=assemble(sec,pc)
 return raw[:off[-1]]
raw=layout(0xbe0000);print('size',len(raw))
for h in bs.walk(fw).blocks:
 if 0x200c0000<=h.target<=0x200d1000 and not h.flags:
  blob=bs.read_span(fw,h.target,h.count)
  pos=blob.find(raw[:120]);print('pos',pos)
  if pos>=0:
   pc=sw(h.target+pos);b=layout(pc);print('PC',hex(pc),hex(pc+len(b)//2),'changes',sum(x!=y for x,y in zip(b,blob[pos:])))
   print('diff',[(hex(i),l,r)for i,(l,r)in enumerate(zip(b,blob[pos:])) if l!=r][:22])
   for d in (pos,pos+len(b)):print(blob[d-24:d+36].hex())
for h in bs.walk(fw).blocks:
 if 0x282e0000<=h.target<=0x282e4000:print(hex(h.target),h.count,h.flags)
print('raw',raw[:54].hex(),raw[-42:].hex())
from collections import Counter
counts=Counter(blob.find(raw[k:k+24])-k for k in range(0,len(raw),6) if blob.find(raw[k:k+24])>=0)
print(counts.most_common(8))
for pos,num in counts.most_common(2):
 pc=sw(0x200c0000+pos);b=layout(pc);print(hex(pc),hex(pc+len(b)//2))
 print('diff',sum(x!=y for x,y in zip(b,blob[pos:])),[(hex(i),l,r)for i,(l,r)in enumerate(zip(b,blob[pos:])) if l!=r][:10])
 for d in (pos,pos+len(b)):print(blob[d-24:d+36].hex())
