from lab107 import *
import drum_layout as dr
exec((y.parent/'insert105/kits97.py').read_text().split('from lab97 import *')[1].split('def pack(')[0])
def slot(t,s):return snd(t)+20+2*s
def word(t,s):return int.from_bytes(u.mem_read(slot(t,s),2),'big')
def write(t,s,val):u.mem_write(slot(t,s),struct.pack('>H',val))
def twinstate():return [(int(u.mem_read(snd(t)+222,1)[0]),[word(t,s) for s in dr.slots[:12]]) for t in range(16)]
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob);assert savekit()==(X/f'control{n}.bin').read_bytes()
 for t in range(16):
  u.mem_write(snd(t)+222,b'\x0f')
  for j,s in enumerate(dr.slots[:12]):
   value=(37*n+11*t+3*j)%128
   if j in (1,5):value=(n*16+t+int(j==5)*64)%128
   if j==7:value=127*((t+n)%2)
   write(t,s,value*256+(73 if j in (0,4) and value!=127 else 0))
 expected=twinstate()
 data=savekit();loadkit(blob);loadkit(data)
 for t,(new,old) in enumerate(zip(twinstate(),expected)):
  assert new==old,(n,t,new,old)
print('10 legacy kits preserved, TWIN 160 track round trips, all twelve controls incl. two fractional tunings and 128 signed codes PASS')
