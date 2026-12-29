from candidate129 import *
import sys
sys.path.insert(0,str(Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()))
import sim,dn2frame as f,simc,visa
print('Cold SHARC boot',syx.name,hashlib.sha256(syx.read_bytes()).hexdigest(),hashlib.sha256(dsp).hexdigest())
s=simc.CSim(f.image_from_sec7(dsp))
s.pc=0x1c12e2
st=s.run(max_insns=620000000,until={0x1ca83e,0x1cd978})
print(st,hex(s.pc),s.icount,'stack',len(s.pcstk),'loops',len(s.loopstk))
assert s.pc==0x1ca83e and st=='until' and not s.pcstk and not s.loopstk and s.icount==561840266
check(s.mem)
from dnfw.waverider import dsp as D
assert [s.mem.r(D.GRAN_STATE_DM+0x700+t*4) for t in (16,17)]==[8519,7500]
print('SHARC fixed table verified 8519,7500')
assert not any(s.mem.r(0x200ac400+4*k) for k in range(256))
from dnfw.perc import costs as cc
peaks=[s.mem.r(D.WORST_DDR+4*(cc.MNM_BASE+t))for t in (16,17)]
print('Live peak table',peaks)
assert peaks==[6815,6000]
from settings135 import *
for t,w in peak135.items():
 assert s.mem.r(D.GRAN_STATE_DM+0x700+t*4)==fixed135[t]
 assert s.mem.r(D.WORST_DDR+4*(cc.MNM_BASE+t))==w
assert not any(s.mem.r(MAP+k*4) for k in [*range(64),*range(1088,2112)])
from dnfw.image import bootstream as bs
assert all(s.mem.r(DELAY+4*j)==int.from_bytes(bs.read_span(dsp,DELAY+4*j,4),'little') for j in range(1024))
print('SHARC fixed',fixed135,'peak',peak135,'BUS scratch clear')
assert all(s.mem.r(0x200e8c00+4*i)==0 for i in range(256))
print('CYCLE guard and blank directory PASS')
sim.save_state(s,p/'pack.snap.gz')
print('SHARC boot from packed candidate PASS')
