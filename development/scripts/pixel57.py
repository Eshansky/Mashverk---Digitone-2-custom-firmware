"""Generate compact read-only ColdFire sprite banks from the approved offline mockup."""
import json,subprocess
from pathlib import Path
def design():
 s=Path('../design/PixelLab/PixelLab.html').read_text()
 data=json.JSONDecoder().raw_decode(s.split('const data=',1)[1])[0]
 drums=json.loads(subprocess.check_output(['node','scripts/body64.cjs']))
 assert len(drums)==4
 for row,frames in zip(data,drums):row['new']=frames
 return data
def build():
 banks=[]
 tables=[]
 for i,row in enumerate(design()):
  assert row['name']=='KICK PERC SNARE METAL OP-4 WAVE CHIP CZ_PHASE WEST EP-73'.split()[i].replace('_',' ')
  keys=[]
  start=len(banks)
  assert len(row['new'])==(121 if i==7 else 128)
  for pixels in row['new']:
   assert min(pixels)>=0 and max(pixels)<357
   # Three bytes per scanline, MSB first. Pad CZ outside its native range.
   b=bytearray(51)
   for p in pixels:
    y,x=divmod(p,21)
    b[3*y+x//8]|=128>>(x%8)
   if b not in banks[start:]:banks.append(b)
   keys.append(banks.index(b,start))
  # Preserve HW63 offsets for all subsequent machines.
  if i<4:
   limit=(15,15,14,13)[i]
   assert len(banks)-start<=limit
   banks.extend([bytes(51)]*(limit-len(banks)+start))
  tables.append(keys+[keys[-1]]*(128-len(keys)))
 assert len(banks)<256
 def arr(name,rows,n):
  return 'static const unsigned char '+name+'[]['+str(n)+']={\n'+''.join(' {'+','.join(map(str,row))+'},\n' for row in rows)+'};\n'
 return arr('px_map57',tables,128)+arr('px_bank57',banks,51)
if __name__=='__main__':Path('scripts/pixel57.inc').write_text(build())
