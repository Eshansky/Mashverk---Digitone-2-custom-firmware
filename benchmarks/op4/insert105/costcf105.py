from pathlib import Path
import sys, statistics
here=Path(__file__).resolve().parent
ver=sys.argv[1]
root=here if ver=='105' else here.parent/'insert104'
__file__=str(root/'route97.py')
exec((root/'route97.py').read_text().split('res=[]')[0])
from types import SimpleNamespace as NS
from emu_coupled_flex import install_smoother_model
install_smoother_model(NS(uc=u,machine=NS(read=u.mem_read,write=u.mem_write)))
m.ensure(0x46a25000);u.mem_write(0x46a25000,bytes.fromhex("a93c000000204e75"))
at_start=pc();u.emu_start(0x46a25000,0x46a25006,count=1);u.reg_write(K.UC_M68K_REG_PC,at_start)
for t in range(16):
 a=sound(t)
 call(env['select97'],a,0,2)
 for j,v in enumerate([83,88,42,49,80,20,56,127]):call(env['lfo4_on_set'],a,120+j,v<<8,0)
def config(n,banks):
 for t in range(16):
  for j in range(3):
   dst=[120,123,126][j] if t<n and j<banks else 0
   u.mem_write(slot(t,1+8*j),struct.pack('>8H',0x7000,0x100,0x4000,dst<<8,0x100,0,0,0x5000))
  call(0x4002549c,sound(t),t)
  call(0x400db052,t)
count=0
def countcode(uc,a,s,d):
 global count
 count+=1
hist=[]
def capture(uc,a,s,d):
 hist.append(struct.unpack('>IIIi',bytes(uc.mem_read(sp()+4,16))))
if ver=='105':u.hook_add(UC_HOOK_CODE,capture,begin=env['collect105'],end=env['collect105'])
for n,banks in [(0,0)]+([(1,1),(8,1),(16,1),(16,3)] if ver=='105' else []):
 config(n,banks)
 for j in range(8):assert irq(j+3)=='ok'
 h=u.hook_add(UC_HOOK_CODE,countcode)
 counts=[];packets=[]
 for j in range(8):
  count=0;hist.clear()
  assert irq(j+3)=='ok'
  counts.append(count)
  packets.append([frame(t,65) for t in range(16)])
  if j==0:print('events',len(hist),hist[:4],hist[-1:])
  assert len(hist)==n*banks,(len(hist),n,banks,hist[:8])
  assert {(a,b) for a,b,k,q in hist}=={(t,j)for t in range(n) for j in range(banks)}
 u.hook_del(h)
 first=[p[0]&255 for p in packets];last=[p[15]&255 for p in packets]
 print(ver,n,banks,'avg',statistics.mean(counts),'peak',max(counts),counts,first,last)
 if n==0:assert first==last==[127,83,88,42,49,80,20,56]
 if n==16 and banks==3:assert first==last and first[1]!=83 and first[4]!=49 and first[7]!=56
assert not m.fault_report(),m.fault_report()[:4]
print('PASS')
