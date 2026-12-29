"""HW89 — keep previous instruments, both guard paths and effect inserts intact."""
from pathlib import Path
from hashlib import sha256
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from verify88 import SHA as previous_sha
import live77_dsp as pf, degrader89 as dg
assert __debug__
BASE=Path('../builds/HW88/DN2-HW88-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW89-candidate.syx')
SHA='653739e83d4a8b97955fa25308b37641df5104506e2cf5c3d06f426558f28cc8'
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw89')
def verify_delta(build):
 assert sha256(BASE.read_bytes()).hexdigest()==previous_sha
 assert sha256(build.read_bytes()).hexdigest()==SHA
 a,b=[load(f.read_bytes()).container for f in (BASE,build)]
 for n in (2,4,5,8):assert a.find(n)==b.find(n),n
 before,after=[im.find(7).unpack() for im in (a,b)]
 assert before==(PRE/'op4.bin').read_bytes() and after==(OUT/'op4.bin').read_bytes()
 code=(OUT/'op4-code.bin').read_bytes()
 assert code==(PRE/'op4-code.bin').read_bytes() and len(code)==65348
 import lpg_dsp
 for x,pc in [('meter.bin',D.SMP_SW),('lpg.bin',lpg_dsp.SW)]:
  payload=(OUT/'hw41'/x).read_bytes()
  for stream in (before,after):
   assert bs.read_span(stream,D.SMP_L2_LOAD+2*(pc-D.SMP_SW),len(payload))==payload
 for base,n in [(D.PERC_L2_LOAD,pf.BASE-D.PERC_L2_LOAD),(pf.BASE+2048,6144),(pf.LUT,2048)]:
  assert bs.read_span(before,base,n)==bs.read_span(after,base,n)
 assert pf.AGE<dg.LO<dg.HISTORY<pf.COLOUR
 assert not any(bs.read_span(after,dg.LO,dg.HISTORY-dg.LO+4))
 for (pc,obj,_),bound in zip(pf.parts(),[pf.FILTER,pf.MAIN,pf.CTRL+0x1c00]):
  assert pc+len(obj)//2<=bound
  assert bs.read_span(after,D.PERC_L2_LOAD+(pc-D.PERC_SW)*2,len(obj))==obj
 text=b.find(3).unpack()
 for name in (b'Drop Density',b'Freeze Density',b'Freeze Time',b'1/32T',b'AUTO'):
  assert name in text,name
 print('HW89 stereo changes confined to PERF on SHARC. Synth code, DJ filter, LPG and guard unchanged. PASS')
src=Path('scripts/verify87.py').read_text()
exec(src[src.index('def check_selector'):src.index("if __name__==")].replace('HW87','HW89').replace('guard87/','perform89/'))
if __name__=='__main__':
 verify_delta(CANDIDATE)
 check_selector()
