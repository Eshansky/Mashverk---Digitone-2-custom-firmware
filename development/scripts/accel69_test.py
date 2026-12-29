from pathlib import Path
src=Path('scripts/accel65_test.py').read_text()
exec(src.split('total=0')[0])
exec('def page_step'+src.split('def page_step')[1].split('def trace')[0].replace('event(1,d,True)','event(knob+1,d,True)').replace('UC_M68K_REG_D3,0','UC_M68K_REG_D3,knob'))
from pages69 import equalizer,pulse
select(6)
u.mem_write(snd+223,b'\7')
for rid,(_,name,slot,lo,hi,init) in enumerate(pulse+equalizer,333):
 descpage=env['pulse_edit_record'] if rid in (338,334) else call(0x400c2474,38) if rid<=340 else call(0x400c24b0,7)
 knob=[rd(descpage+8+4*j) for j in range(8)].index(rid)
 rec=call(0x400c2418,rid)
 desc=rd(rec+16)
 print(rid,name,hex(desc),rd(rec+4),end=' ')
 for sign in (1,-1):
  u.mem_write(state,bytes(256));u.mem_write(ctrl,bytes(256))
  v=lo if sign>0 else hi
  call(0x40037b74,ps,rid,v<<8,0,0,1,1)
  visited={v}
  for d in [1]*6+[3 if hi==127 else 6]*(4*(hi-lo))+[9,15,30,-15,-9]:
   delta=tick(orig,(ctrl,knob),d*sign*rd(rec+4),desc)
   actual=page_step(rid,d*sign)
   assert actual==delta,(rid,d,actual,delta)
   if not actual:continue
   v=max(lo,min(hi,v+(delta>>8)))
   call(0x40037b74,ps,rid,v<<8,0,0,1,1)
   assert call(0x4003713c,ps,rid)==v<<8
   visited.add(v)
  print(len(visited),end=' ')
  assert len(visited)==hi-lo+1,(rid,sign,visited)
 print('OK')
print('16 stock knob profiles PASS')
