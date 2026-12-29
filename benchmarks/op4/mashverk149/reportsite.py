import sys
from kernel import *
sys.path.insert(0,str(Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()))
import visa
d=(p.parent/'wt144/final7.bin').read_bytes()
for j in [0x1c1b54,0x1c1ec0]:
 stop=j+63
 while j<stop:
  a=bs.read_span(d,D.sw_to_load(j),6)
  x=visa.decode(list(struct.unpack('<HHH',a)),j)
  print(hex(j),a.hex()[:4*x.size],x.text);j+=x.size
