import gate_hwrules as g
import sys
import pathlib
old=g.ranges
def inspect():
 import dn2frame
 for f in ('reference','OP4-fast-emulator-only'):
  img=dn2frame.image_from_sec7(g.section7(pathlib.Path('../builds/'+f+'.syx')))
  for x in img.linear(old()[1][0],end=0xbda495,stop_invalid=False):
   if any(-3<=x.sw-a<17 for a in [0xbd82e8,0xbd8c1a,0xbd9004,0xbda485]):print(f[:3],hex(x.sw),x.size,x.text)
 sys.exit()
g.ranges=inspect
g.main()
