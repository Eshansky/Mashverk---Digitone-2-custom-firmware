"""Limit HW91 changes to the four retrigger paths and its assembler relocations."""
from pathlib import Path
from hashlib import sha256
import re
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from verify90 import SHA as base_sha
from dnfw.perc import program as P,guard as G
BASE=Path('../builds/HW90/DN2-HW90-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW91-candidate.syx')
SHA='a6ffc6124e6f99a628242218e8948ba2b313b25079b9bb01a660873c02826837'
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw91')
def verify_delta(build):
 assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==base_sha
 assert sha256(build.read_bytes()).hexdigest()==SHA
 a,b=[load(f.read_bytes()).container for f in (BASE,build)]
 for n in (2,3,4,5,8):assert a.find(n)==b.find(n),n
 before,after=[im.find(7).unpack() for im in (a,b)]
 assert before==(PRE/'op4.bin').read_bytes() and after==(OUT/'op4.bin').read_bytes()
 old=(PRE/'op4-code.bin').read_bytes()
 new=(OUT/'op4-code.bin').read_bytes()
 assert len(old)==65708 and len(new)==68030
 def normalized(p):
  return [re.sub(r'0xbe[0-9a-f]{4}|_[0-9]+[.]','XYZ',line.split('//')[0].strip()) for line in p.read_text().splitlines()]
 left,right=[normalized(folder/'op4.asm') for folder in (PRE,OUT)]
 # Only insertions around the four frame decoders and the three reads
 # of local key-up / hammer velocity may differ after label relocation.
 i=j=0
 for u,v,x,y in [
  (3229, 3229, 3229, 3416),
  (3405, 3405, 3592, 3620),
  (3440, 3444, 3655, 3656),
  (3475, 3491, 3687, 3688),
  (6567, 6567, 6764, 6883),
  (6831, 6831, 7147, 7181),
  (9784, 9784, 10134, 10283),
  (10377, 10377, 10876, 10924),
  (10411, 10415, 10958, 10959),
  (13193, 13193, 13737, 13856),
  (13601, 13601, 14264, 14312)]:
  assert left[i:u]==right[j:x],(i,j,u,x)
  if u!=v: assert right[x:y] in (['R0 = DM(7, I2);'],['R4 = DM(5, I2);'])
  i,j=v,y
 assert left[i:]==right[j:]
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
 print('HW91. ColdFire, bootstrap and other sections match HW90. SHARC changes confined to the voice code. Normalized assembly outside the four retrigger paths matches HW90. PASS')
if __name__=='__main__':verify_delta(CANDIDATE)
