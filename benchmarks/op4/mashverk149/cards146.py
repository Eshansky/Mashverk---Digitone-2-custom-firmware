"""Reproduce held-step FX screens with representative locks, after the numeric overlay."""
from lab97 import *
exec((y/'gridtest146.py').read_text().split('for m in (0,1,2,3,4,5,6,7,8):')[0])
for m,knobs in [(0,{1:62,3:98,7:7}),(6,{0:89,7:106}),(8,{0:22,5:76,7:108})]:
 select(m)
 if not m:
  for i,k in enumerate([0x0b0f,0xff8a,0xf080,0xedcf]):call(env['ext_set'],snd,16+i,k)
 for j in range(8):
  timer=call(0x40113346,view+148,j)
  if timer:put(timer,0)
 held(12);off=pixels(handler());base=row(snd)
 for k,v in knobs.items():assert call(sym['sl_lock_set'],tab,0,12,k+2,m*256+v)
 on=pixels(handler());assert off!=on
 print(m,len(off^on),'changed display pixels')
 show(f'Fx-{m}')
 held();assert row(snd)==base
 for k in knobs:assert call(sym['sl_lock_set'],tab,0,12,k+2,65535)
print('PASS isolated panel previews')
