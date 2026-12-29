"""Limit HW92 changes to the four retrigger paths and its assembler relocations."""
from pathlib import Path
from hashlib import sha256
import re
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from verify91 import SHA as base_sha
from dnfw.perc import program as P,guard as G
BASE=Path('../builds/HW91/DN2-HW91-OS1.11.syx')
CANDIDATE=Path('../builds/OP4-HW92-candidate.syx')
SHA='139e57d4c87210c18eb4fac0ebd678c6d8c1ce1001c766249432bcaa6dfe00ac'
OUT=Path('../benchmarks/op4')
PRE=Path('../backups/pre-hw92')
def verify_delta(build):
 assert __debug__ and sha256(BASE.read_bytes()).hexdigest()==base_sha
 assert sha256(build.read_bytes()).hexdigest()==SHA
 a,b=[load(f.read_bytes()).container for f in (BASE,build)]
 for n in (2,3,4,5,8):assert a.find(n)==b.find(n),n
 before,after=[im.find(7).unpack() for im in (a,b)]
 assert before==(PRE/'op4.bin').read_bytes() and after==(OUT/'op4.bin').read_bytes()
 old=(PRE/'op4-code.bin').read_bytes()
 new=(OUT/'op4-code.bin').read_bytes()
 assert len(old)==68030 and len(new)==70012
 def normalized(p):
  return [re.sub(r'0xbe[0-9a-f]{4}|_[0-9]+[.]','XYZ',line.split('//')[0].strip()) for line in p.read_text().splitlines()]
 left,right=[normalized(folder/'op4.asm') for folder in (PRE,OUT)]
 # New instructions occur only before/after the four drum decoders.
 i=j=0
 for u,v,x,y in [
  (2563, 2563, 2563, 2682),
  (2775, 2775, 2894, 2922),
  (4141, 4141, 4288, 4411),
  (4324, 4324, 4594, 4622),
  (5154, 5154, 5452, 5575),
  (5334, 5334, 5755, 5783),
  (5858, 5858, 6307, 6430),
  (6038, 6038, 6610, 6638)]:
  assert left[i:u]==right[j:x],(i,j,u,x)
  assert u==v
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
 print('HW92. ColdFire, bootstrap and other sections match HW91. SHARC changes confined to the voice code. Normalized assembly outside the four retrigger paths matches HW91. PASS')
if __name__=='__main__':verify_delta(CANDIDATE)
