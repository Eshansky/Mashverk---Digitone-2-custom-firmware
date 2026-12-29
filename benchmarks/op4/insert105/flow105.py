from pathlib import Path
here=Path(__file__).resolve().parent
import sys
sys.argv=['test','105']
exec((here/'costcf105.py').read_text().split('for n,banks in [(0,0)]')[0])
for t in range(8,16):
 call(env['select97'],sound(t),0,3)
 for j,v in enumerate([23,55,64,49,0,1,56,127]):call(env['lfo4_on_set'],sound(t),120+j,v<<8,0)
def prep(kind):
 config(16,3)
 for t in range(16):
  for j in range(3):
   if kind=='stock':half(slot(t,4+j*8),[67,95,98][j]<<8)
   if t>=8 and j==0 and kind!='stock':half(slot(t,4),121<<8)
   half(slot(t,8+j*8),(64+16*int(kind!='off' and t%2==0))<<8)
  call(0x4002549c,sound(t),t)
  call(0x400db052,t)
out=[]
for k,kind in enumerate(['on','off','on','off','on','off','on','off','stock','on']):
 prep(kind)
 imgs=[bytes(u.mem_read(sound(t)+20,202))for t in range(16)]
 values=[]
 h=u.hook_add(UC_HOOK_CODE,countcode)
 for j in range(8):
  count=0;hist.clear()
  assert irq(3+k*8+j)=='ok'
  values.append(count)
  if kind!='stock':assert len(hist)==48
  out.append([frame(t,65) for t in range(16)])
 u.hook_del(h)
 assert imgs==[bytes(u.mem_read(sound(t)+20,202))for t in range(16)]
 for t in range(16):
  v=8*int(kind=='on' and t%2==0)
  knobs=[83+v,88,42,49+v,80,20,56+v,127] if t<8 else [8+23**2*1000//16129,55+v,64,49+v,0,1,56+v,127]
  live=[out[k*8+((i+1)&7)][t]&255 for i in range(8)]
  assert live==knobs,(t,k,live,knobs)
 print(k,kind,statistics.mean(values),max(values))
assert not m.fault_report()
(here/'flow105.bin').write_bytes(b''.join(struct.pack('>16H',*line) for line in out))
print('80 IRQs with three LFOs, Tape and Reverse, 1280 checked words, no stored patch changes PASS')
