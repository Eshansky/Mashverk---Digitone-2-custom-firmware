from candidate114 import *
import sys
sys.path.insert(0,str(Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()))
import sim,dn2frame as f,simc,visa
ref=load((p.parents[2]/'builds/HW113a/DN2-HW113a-OS1.11.syx').read_bytes()).container.find(7).unpack()
image=f.image_from_sec7(dsp)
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
if sys.argv[1]=='direct':
 s=fresh(image)
 run(s,finish)
 check(s.mem)
 assert not any(words(s.mem,start,256)) and not s.pcstk and not s.loopstk
 assert s.icount==561840248+18
 sim.save_state(s,p/'c-114-main.snap.gz')
 print('SHARC boot from unpacked SysEx to scheduler, no runtime modifications PASS')
else:
 a=fresh(f.image_from_sec7(ref))
 b=fresh(image)
 for s in (a,b):
  run(s,site)
  assert words(s.mem,primary,16)==[old+t*128 for t in range(16)]
  assert not any(words(s.mem,old+1024,256))
 assert registers(a)==registers(b)
 assert not any(words(b.mem,start,256))
 prior=words(b.mem,mirror,16)
 run(b,entry)
 run(b,site+3)
 run(a,site+3)
 assert registers(a)==registers(b)
 assert words(b.mem,mirror,16)==prior
 assert words(a.mem,primary,8)==words(b.mem,primary,8)
 assert words(b.mem,primary+32,8)==[pointer(t) for t in range(8,16)]
 for m in (a,b):run(m,0x1c1581)
 check(b.mem)
 assert words(a.mem,primary,16)==words(a.mem,mirror,16)
 assert words(a.mem,0x257ee8,1024)==words(b.mem,0x257ee8,1024)
 for m in (a,b):run(m,finish)
 check(b.mem)
 assert registers(a)==registers(b)
 assert b.icount-a.icount==18
 # Compare all data actually written before the scheduler, not executable regions.
 allowed={base+4*t for t in range(8,16) for base in (primary,mirror)}
 print('compare written init memory')
 diff={}
 for addr,v in a.mem.words.items():
  if v!=b.mem.r(addr):diff[addr]=(v,b.mem.r(addr))
 for addr,v in b.mem.words.items():
  if addr not in diff and v!=a.mem.r(addr):diff[addr]=(a.mem.r(addr),v)
 print('changes',len(diff),'outside tables',[(hex(x),tuple(map(hex,diff[x]))) for x in sorted(set(diff)-allowed)[:12]])
 assert set(diff)==allowed
 print('HW113a and HW114 from reset, only 16 table entries differ at scheduler PASS')
