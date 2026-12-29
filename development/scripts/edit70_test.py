"""Front-panel arrows and encoders -> stored sound -> a second live sound."""
from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('seen.clear()')])
press(yes)
stored=0x80031111
dest=0x80036001
def row(addr):return [call(env['ext_get'],addr,j)&65535 for j in range(20)]
before=row(snd)
for i in range(16):
 press(right)
assert row(snd)==before
setval(337,59);setval(340,126);setval(335,11);setval(336,25)
for i in range(16):
 press(up if i in (0,1,7,13,14,15) else down)
 setval(338,1+(i*3)%8)
 press(right)
after=row(snd)
assert after[12]==59<<8
for i in range(16):
 raw=after[16+i//4]>>(4*(i%4))&15
 assert (raw&7)==(i*3)%8 and bool(raw&8)==(i in (0,1,7,13,14,15))
u.mem_write(stored-1,bytes([0x51])*361)
assert call(0x400dd6a6,stored,snd,0)&255
assert u.mem_read(stored-1,1)==b'Q' and u.mem_read(stored+359,1)==b'Q'
assert call(0x400dd1ea,dest,stored)&255
assert row(dest)==after
print('Arrows and encoder edits through 359-byte sound writer and reader PASS')
