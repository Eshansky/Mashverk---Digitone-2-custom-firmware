"""Synthetic TWIN volume using the same total byte count and number of slots as the read-only status."""
from paths129 import *
def seed(d):
 for k in range(64):
  name=('Synthetic %02d'%(k+1)).encode()
  n=113488+(48 if k==63 else 0)
  src=em.fixture(n)
  for side in (2*k,2*k+1):
   head=(be(0x54575331,side,10+side,len(src),zlib.crc32(src))+name).ljust(508,b'\0')
   at=side*524288
   d.twin.data[at:at+512]=head+be(zlib.crc32(head))
   d.twin.data[at+512:at+512+len(src)]=src
