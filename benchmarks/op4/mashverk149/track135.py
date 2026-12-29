import sys
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.image import bootstream
from dnfw.waverider import dsp as d
sys.path.insert(0,str(Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()))
import dn2frame as fr
img=fr.image_from_sec7(Path(__file__).with_name('final7.bin').read_bytes())
for a,b in [(0x1c244d,0x1c2712),(0x1c302d,0x1c3158),(0x1c9f0f,0x1c9fe5)]:
 for i in img.linear(a,end=b,stop_invalid=False):
  print(hex(i.sw),i.text)
