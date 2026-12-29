"""Paired 16 CHIP tests with the actual HW74 CF volume words on the 32-sample SHARC runner."""
from pathlib import Path
import sys,json,hashlib
import op4_coldfire as cf
root=Path('../builds/HW74/checks')
on=int(sys.argv[1])
N=int(sys.argv[2]) if len(sys.argv)>2 else 16
nblocks=int(sys.argv[3]) if len(sys.argv)>3 else 5
cost_override=int(sys.argv[4]) if len(sys.argv)>4 else 0
sys.argv=['chip74_dsp.py','0','0','74',str(N),'chipgate',str(nblocks),'8']
initial=json.loads((root/'initial.json').read_text())['8']
frame_cf=0x80005e60
def half(a,k):cf.u.mem_write(a,int(k).to_bytes(2,'big'))
half(frame_cf+216,120*120)
for i in range(16):
 key=cf.kit+52+1163*i
 cf.put(0x800052a8+i*4,key)
 cf.u.mem_write(key+222,bytes([8 if i<N else 4]))
 for k,x in [(8,5<<8),(9,16<<8),(10,0),(11,5<<8),(12,64<<8),(14,256),(15,(127<<8)*on),(16,0x7f60|(8+(i%8))),(17,0xf789),(18,0x0ae7),(19,0xf0af)]:
  cf.call(cf.env['ext_set'],key,k,x)
def gateframe(f,start):
 half(frame_cf+34,(1<<N)-1 if start else 0)
 for t in range(N):half(frame_cf+348+146*t,110<<8)
 cf.call(cf.env['env_tick'])
 values=[]
 for t in range(N):
  gain=cf.rd(frame_cf+348+146*t)>>16
  values.append(gain)
  f.param(t,90,gain)
 return values
src=Path('scripts/hw50_timed.py').read_text()
src=src.replace('for i,slot in enumerate(layout.slots):f.param(t,slot,layout.raw(i,patch[i]))','for slot,value in initial.items():f.param(t,int(slot),value)')
src=src.replace('  for t in slots:\n   f.header(FR.FILTER,t,ft)\n   for k,x in enumerate([kind,0 if ft==6 else 60,127,127 if ft==6 else 95,0,0,30,50,35,1],66):f.param(t,k,x<<8)','  gain=gateframe(f,start)')
assert 'gain=gateframe' in src
src=src.replace("if mode in scenes:","if mode=='chipgate':").replace('row=dict(n=n,','row=dict(gain=gain,n=n,')
src=src.replace('  print(json.dumps({k:x for k,x in row.items() if k not in (\'ptrs\',\'peaks\')}),flush=True);rows.append(row)','  print(json.dumps({k:row[k] for k in ("b","trigger","gain","cycles","load","skips","skipped","voice","raw","peaks","dry","bad_post","bad_raw")}),flush=True);rows.append(row)')
src=src.replace("m2.poke(init.state,L.C", "assert image==cf.fw.container.find(7).unpack()\nm2.poke(init.state,L.C")
src=src.replace('   ticks.append(cycles(r))',"""   if not ticks:
    weights=[w(L.mnm.scratch+PP.MNM_COSTS_OFF+4*i) for i in slots]
    print('runtime weights',weights,'limit',PP.MNM_BUDGET,'simulation override',cost_override,flush=True)
    if cost_override:
     for t in slots:m2.poke(r.state,L.mnm.scratch+PP.MNM_COSTS_OFF+4*t,cost_override)
   ticks.append(cycles(r))""")
exec(src)
