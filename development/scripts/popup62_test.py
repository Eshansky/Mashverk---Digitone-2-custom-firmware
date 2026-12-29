from op4_coldfire import *
from unicorn import UC_HOOK_CODE
import popup62 as names,op4_layout as op,wave_layout as w,chip_layout as ch,cz17_layout as cz,west_layout as sc,drum_layout as dr
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
machines={6:([p[1] for p in op.params]+op.extra_ids,op.labels+op.extra_labels,names.op)}
for t,module,long in [(7,w,names.wave),(8,ch,names.chip),(9,cz,names.cz),(10,sc,names.west)]:
 machines[t]=(module.ids[:len(long)],module.labels[:len(long)],long)
for i,t in enumerate(dr.types):machines[t]=(dr.ids,dr.labels[i],names.drums[i])
def string(a):return bytes(u.mem_read(a,32)).split(b'\0')[0].decode('ascii')
def rec(r,off):return rd(0x468fffcc+r*60+off)
def capture(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 put(rd(a+4),rd(a+8))
u.mem_write(0x401ce69e,b'\x4e\x75')
u.hook_add(UC_HOOK_CODE,capture,begin=0x401ce69e,end=0x401ce69e)
def popup(r):
 dst=0x8006a000;put(dst,0)
 u.reg_write(UC_M68K_REG_A0,dst)
 call(0x400365c8,0,r)
 return string(rd(dst))
def snapshot():return [(rec(i,40),rec(i,48)) for i in machines[6][0]]
def select(t,tr,k):
 u.mem_write(0x42431a6c,bytes([tr]))
 snd=kit+52+tr*1163
 u.mem_write(snd+222,bytes([t]))
 u.mem_write(snd+20+2*dr.slots[1],dr.raw(1,k).to_bytes(2,'big'))
 call(sy['wr_names'])
before=snapshot()
rows=[]
for t in range(5,15):
 ids,short,long=machines[t]
 assert len(ids)==len(short)==len(long)
 for k in (range(4) if t in (11,12) else [0,2,3] if t==5 else [0]):
  select(t,(t+k)%16,k)
  for j,r in enumerate(ids):
   s,l=short[j],long[j]
   special=(t,j) in [(11,5),(12,13)]
   if special:
    s=(dr.snare_f if t==11 else dr.metal_f)[k]
    l=(names.snare if t==11 else names.metal)[k]
   if t==5 and j in (5,14):
    special=True
    s=(dr.perc_f if j==5 else dr.perc_g)[max(0,k-1)]
    l=(names.perc_f if j==5 else names.perc_g)[max(0,k-1)]
   a=popup(r);b=string(rec(r,48))
   assert (a,b)==(l,s),(t,k,j,r,a,b,l,s)
   if not k or special:rows.append((t,j,s,l))
 print(t,len(ids),flush=True)
for t in range(5):
 select(t,0,0)
 assert snapshot()==before,t
assert len(rows)==264
Path('../builds/HW69/checks/names.tsv').write_text(''.join(f'{t}\t{j}\t{s}\t{l}\n' for t,j,s,l in rows))
print('254 parameters + 10 variants, stock restore PASS')
