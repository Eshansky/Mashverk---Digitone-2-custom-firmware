"""Cold-start section 7 of each SysEx in the C simulator with no instruction hooks."""
from pathlib import Path
from release97 import CANDIDATE,BASE,STOCK,load,sha256
import sys,time
tools=Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()
sys.path.insert(0,str(tools))
sys.path.append(str(Path('../music/Snowglass/.audiolibs').resolve()))
import sim,dn2frame as f,simc
root=Path(__file__).parent
def boot(path,tag):
 raw=path.read_bytes()
 data=load(raw).container.find(7).unpack()
 print('boot',tag,sha256(raw).hexdigest(),sha256(data).hexdigest())
 image=f.image_from_sec7(data)
 start=time.monotonic()
 s=simc.CSim(image)
 s.pc=0x1c12e2
 for j in range(80):
  st=s.run(max_insns=10_000_000,until={0x1ca83e,0x1cd978})
  print(tag,s.icount,hex(s.pc),'stack',len(s.pcstk),'loops',len(s.loopstk),'status',st,round(time.monotonic()-start,1),'s',flush=True)
  if s.icount==80000000:sim.save_state(s,root/f'c-{tag}-80.snap.gz')
  if st!='max':break
 assert s.pc==0x1ca83e and st=='until'
 sim.save_state(s,root/f'c-{tag}-main.snap.gz')
 print('SHARC main to scheduler entry PASS',tag,s.icount)
 return (s.icount,s.pc,s.I,s.M,s.L,s.Bx,s.pcstk,s.loopstk,s.ststk,s.sysr,s.px.R,s.py.R,s.mem.mmr)
new=boot(CANDIDATE,'105')
base=boot(BASE,'96')
assert new==base
print('HW105 and HW96 same registers, loop and PC stacks, MMRs and instruction count at scheduler PASS')

