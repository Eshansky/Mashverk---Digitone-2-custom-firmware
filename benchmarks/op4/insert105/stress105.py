from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.argv=['stress','105']
exec((here/'costcf105.py').read_text().split('for n,banks in [(0,0)]')[0])
# Trigger simulated notes in a full IRQ. Reset only the trigger bitfield.
def trigger(uc,addr,size,d):
 half(0x80005e60+34,0xffff if j==0 else 0)
 half(0x80005e60+36,0)
u.hook_add(UC_HOOK_CODE,trigger,begin=env['env_tick'],end=env['env_tick'])
for mode in [0,1]:
 config(16,3)
 for t in range(16):
  for k,v in [(101,0),(103,127),(104,122 if mode else 67),(108,80)]:call(env['lfo4_on_set'],sound(t),k,v<<8,0)
  if mode==0:
   for k,dst in enumerate([95,96,98]):half(slot(t,4+8*k),dst<<8)
  call(0x4002549c,sound(t),t)
  call(0x400db052,t)
 vals=[];pipe=[]
 h=u.hook_add(UC_HOOK_CODE,countcode)
 for j in range(24):
  count=0;hist.clear()
  assert irq(j+3)=='ok'
  assert len(hist)==48*mode
  vals.append(count)
  pipe.append([frame(t,65)&255 for t in range(16)])
 u.hook_del(h)
 print('EXT' if mode else 'STD','16 x 3 + MOD',statistics.mean(vals[8:]),max(vals),[a[0] for a in pipe[:8]])
 assert all(len(set(a))==1 for a in pipe)
 assert [a[0] for a in pipe[-8:]]==([127,91,88,74,57,80,20,64] if mode else [127,83,88,42,49,80,20,56])
assert not m.fault_report()
print('Three LFOs and Mod Envelope into four simultaneous Tape parameters, 16 voices, 48 active IRQs PASS')
