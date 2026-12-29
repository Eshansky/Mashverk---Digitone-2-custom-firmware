from candidate114 import *
import sys
sys.path.insert(0,str(Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()))
import sim,dn2frame as f,simc,visa
ref=load((p.parents[2]/'builds/HW113a/DN2-HW113a-OS1.11.syx').read_bytes()).container.find(7).unpack()
p=Path(__file__).parent; image=f.image_from_sec7((p/(sys.argv[1]+"7.bin")).read_bytes())
print(meta['sha'],meta['sha7'])
def registers(s):
 return (s.I,s.M,s.L,s.Bx,s.pcstk,s.loopstk,s.ststk,s.sysr,s.px.R,s.py.R,s.mem.mmr)
def run(s,to):
 st=s.run(max_insns=620000000,until={to,0x1cd978})
 print(st,hex(s.pc),s.icount,'stack',len(s.pcstk),'loops',len(s.loopstk),flush=True)
 assert s.pc==to and st=='until'
def fresh(img):
 s=simc.CSim(img)
 s.pc=0x1c12e2
 return s
finish=0x1ca83e
s=fresh(image)
run(s,finish)
check(s.mem)
assert not any(words(s.mem,start,256)) and not s.pcstk and not s.loopstk
assert s.icount==561840266
sim.save_state(s,p/(sys.argv[1]+'.snap.gz'))
