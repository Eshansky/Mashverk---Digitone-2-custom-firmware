"""Verify 16 actual synthesizer entries as well as the guard counter."""
from fixture import *
import candidate122 as new
import csv,struct
def replay(fw,op,disperser,blocks,mode):
 z=Run(fw)
 kind=16 if op==9 else 17
 nominal=op*26880+(16-op)*(8519 if kind==16 else 7348)
 costs=[];missing=0;lost=0;peak=0
 voices=[];active=set();mask=set(range(16))
 def inspect(s,op):
  if s.pc==0xbf2000:voices.append(s.mem.r(e.C['t']))
 z.s.on_insn=inspect;z.s.on_insn_pcs={0xbf2000}
 def counts(offset):
  return [z.r(PP.MNM_SCRATCH+offset+4*i) for i in range(16)]
 for j in range(blocks):
  voices.clear()
  frame=mpacket(kind,op,True,disperser,j)
  if mode=='chord':
   frame=bytearray(frame)
   for i in range(16):struct.pack_into('<H',frame,0xa5a+2*i,0 if i<op else 1)
   frame=bytes(frame)
  cycles=z.go(frame);costs.append(cycles)
  assert not z.r(G.BLOWN_COUNT) and len(voices)==len(set(voices))
  missing+=16-len(voices)
  omitted=sum(1<<i for i in mask-set(voices))
  slots=counts(PP.MNM_COSTS_OFF)
  assert sum(slots)==z.r(e.C['mcost'])
  skips=z.r(G.SKIPS)
  w.writerow([fw.p.name,op,disperser,mode,j,cycles,len(voices),hex(omitted),skips-lost,sum(slots)])
  lost=skips
  if j>2:
   v=np.stack([e.as_float(row)for row in e.allout(z.x)[1]])
   assert np.isfinite(v).all()
   peak=max(peak,float(np.abs(v).max()))
   active.update(np.where(np.any(v,axis=1))[0].tolist())
   if mode=='lanes':
    if fw is new:assert sum(slots)==nominal
    else:assert 0<sum(slots)<=nominal
    if j>=16:assert sum((z.r(0x200de000+256*i)&0xf000)==0x5000 and z.r(0x200de008+256*i)==1 for i in range(16))==16*disperser
 print(fw.p.name,op,16-op,mode,'disp',disperser,'blocks',blocks,'mean',round(np.mean(costs[32:])*100/P,3),'peak',round(max(costs)*100/P,3),'guard',lost,'missed',missing,'active',len(active),'level',round(peak,3),flush=True)
 assert len(active)==16 and peak>0 and lost<=missing
 if fw is new:assert missing==0
def batch(n,fx,length=1152):
 extra='' if length==1152 else f'-{length}'
 with (here/f'dispatch-{n}-{fx}{extra}.csv').open('w') as out:
  global w
  w=csv.writer(out);w.writerow('version op4 disp mode block cycles synth_calls missing_mask guard_skips weight'.split())
  for fw in ([new,old] if length==1152 else [new]):replay(fw,n,fx,length,'lanes')
  if (n,fx)==(12,0):replay(new,12,0,320,'chord')
if __name__=='__main__':
 import sys
 batch(*map(int,sys.argv[1:]))
