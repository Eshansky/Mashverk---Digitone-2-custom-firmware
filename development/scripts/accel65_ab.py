"""One continuous fast turn, actual page -> setter -> getter in both builds."""
import sys
from pathlib import Path
src=Path('scripts/accel65_test.py').read_text()
init=src.split('total=0')[0].replace('assert hook!=orig','')
if sys.argv[1]=='64':
 base=Path('../backups/pre-hw65/scripts')
 init=init.replace("exec(Path('scripts/snap55_panel.py').read_text().split('event(17,1)')[0])",Path('scripts/snap55_panel.py').read_text().split('event(17,1)')[0])
 init=init.replace("exec(Path('scripts/panel48.py').read_text().split('total=0')[0])",Path('scripts/panel48.py').read_text().split('total=0')[0])
 init=init.replace('from op4_coldfire import *',(base/'op4_coldfire.py').read_text()).replace('../benchmarks/op4/hw41/symbols.json','../backups/pre-hw65/symbols.json')
exec(init)
exec('def page_step'+src.split('def page_step')[1].split('def trace')[0].replace('event(1,d,True)','event(knob+1,d,True)').replace('UC_M68K_REG_D3,0','UC_M68K_REG_D3,knob'))
for t,j in [(14,7),(7,3),(10,4),(6,11),(6,44),(8,3),(9,8),(13,8)]:
 select(t);rid=oid[j];knob=j%8
 for sign in [1,-1]:
  x=0 if sign==1 else 127
  u.mem_write(state,bytes(256));u.mem_write(ctrl,bytes(256))
  u.mem_write(snd+20+slots[j]*2,struct.pack('>H',0x4200|(x^64) if t==6 and j>=44 else x<<8))
  seq=[];stock=x
  for i in range(9):
   d=12*sign
   change=page_step(rid,d)
   stock=max(0,min(127,stock+tick(orig,(ctrl,knob),d,ref)//256))
   if change:
    call(0x40037b74,ps,rid,max(0,min(32512,(x<<8)+change)),0,0,1,1)
    x=call(0x4003713c,ps,rid)>>8
   seq.append(x)
   if sys.argv[1]=='65':assert x==stock,(t,j,seq,stock)
  print(t,j,seq)
