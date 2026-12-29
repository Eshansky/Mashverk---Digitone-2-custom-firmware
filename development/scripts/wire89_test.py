"""Pass actual ColdFire frames to the packed SHARC transport while FILT is active."""
from pathlib import Path
src89=Path('scripts/live81_ui.py').read_text().replace('HW81','HW89')
exec(src89.split("if rev=='77':\n func(1)")[0])
exec(src[src.index('F=0x80005e60'):src.index('packets=[]')])
import lab89 as sh
import degrader89 as dg
assert sh.data==fw.container.find(7).unpack()
openclose()
assert key(10) and key(12) and key(27) and rd(state+4)==4
assert key(11) and rd(state)==1
for k in (6,7):
 assert turn(k,9) and turn(k,1) and val(k)==16
for k in range(5):assert turn(8,1)
assert turn(1,25)
assert val(8)==9 and val(1)==47
hw(F+216,360*120)
u.mem_write(0x42c5a9d8,b'\x02')
def blocks(step,n):
 hw(0x42c5a920,step-1)
 result=[]
 for i in range(n):
  frame()
  v=msg((i&1)<<8)
  sh.packet(v)
  for j in range(64):sh.fput(sh.z.MIX_BUF+4*j,.25 if j<32 else -.5)
  sh.main()
  result.append(v)
 return result
tx=blocks(15,16)
assert [v>>12 for v in tx]==[6,8,7,1,6,8,7,2,6,8,7,3,6,8,7,5]
assert sh.get(sh.df.CTRL)==43 and not sh.get(sh.z.BRAKE)
assert [sh.get(sh.z.COLOUR+4*j) for j in range(16)]==[111 if j in (3,7) else 0 for j in range(16)]
assert sh.get(dg.REQUEST)==1000 and sh.fget(dg.WET)==1 and not sh.get(dg.CUT)
blocks(16,6)
assert sh.fget(dg.OPEN)==1 and not sh.get(dg.WET)
assert all(sh.fget(sh.z.MIX_BUF+4*j)==0 for j in range(64))
blocks(1,8)
assert sh.fget(dg.OPEN)==0 and not sh.get(dg.WET)
assert sh.fget(sh.z.MIX_BUF)==.25
blocks(15,6)
assert sh.fget(dg.WET)==1
openclose()
blocks(5,12)
assert not any(sh.get(x) for x in [dg.ENABLE,dg.WET,dg.CUT,dg.HEAD,dg.HISTORY,dg.REQUEST])
assert sh.get(sh.df.CTRL)==43 and bytes(u.mem_read(kit,19000))==orig
print('Packed ColdFire -> SHARC. 16 voices, FILT mask, DIFF, ping, FREZ on 15, DROP on 16, dry on 1, PERF exit and kit integrity PASS')
