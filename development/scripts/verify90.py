"""Limit HW90 changes to WEST and its assembler relocations."""
from pathlib import Path
from hashlib import sha256
import re
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from verify89 import SHA as base_sha
from dnfw.perc import program as P,guard as G
BASE=Path('../builds/HW89/DN2-HW89-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW90-candidate.syx')
SHA='ae89bda133632d5ec6ea15e3e24de4f49313e4dfb4be996584820f8776d49793'
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw90')
def verify_delta(build):
 assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==base_sha
 assert sha256(build.read_bytes()).hexdigest()==SHA
 a,b=[load(f.read_bytes()).container for f in (BASE,build)]
 for n in (2,3,4,5,8):assert a.find(n)==b.find(n),n
 before,after=[im.find(7).unpack() for im in (a,b)]
 assert before==(PRE/'op4.bin').read_bytes() and after==(OUT/'op4.bin').read_bytes()
 old=(PRE/'op4-code.bin').read_bytes()
 new=(OUT/'op4-code.bin').read_bytes()
 assert len(old)==65348 and len(new)==65708
 def normalized(p):
  return [re.sub(r'0xbe[0-9a-f]{4}|_[0-9]+[.]','XYZ',line.split('//')[0].strip()) for line in p.read_text().splitlines()]
 left,right=[normalized(folder/'op4.asm') for folder in (PRE,OUT)]
 assert left[:12080]==right[:12080] and left[-5265:]==right[-5265:]
 assert left[12080:12082]==['R12 = R11 + R12;','I3 = R12;']
 assert left[-5265]=='R0 = DM(0x2dde98);'
 assert (G.SYNTH_COLD_LIMIT,G.SYNTH_COLD_ALLOWANCE,P.MNM_BUDGET)==(288000,312000,1000000)
 # Compare the bytes loaded by the SHARC boot stream, including implicit zero runs.
 # Only the code payload up to its actual length may differ.
 def payload(data,code):
  assert bs.read_span(data,D.PERC_L2_LOAD,len(code))==code
  out={}
  for block in bs.walk(data).blocks:
   if not block.count: continue
   blob=data[block.payload_at:block.payload_at+block.count] if block.has_payload else bytes(block.count)
   start=block.target
   for i,x in enumerate(blob):
    if not D.PERC_L2_LOAD<=start+i<D.PERC_L2_LOAD+len(new):
     out[start+i]=x
  return out
 assert payload(before,old)==payload(after,new)
 assert not any(bs.read_span(before,D.PERC_L2_LOAD+len(old),len(new)-len(old)))
 print('HW90. ColdFire, bootstrap and other sections match HW89. SHARC changes confined to the voice code. Normalized assembly outside WEST matches HW89. PASS')
if __name__=='__main__':verify_delta(CANDIDATE)
