from dnfw.mods import platform
from pathlib import Path
import struct
p=Path(__file__).resolve().parent
main,ch=platform.split((p.parent/'wt135/cf.bin').read_bytes())
tab=next(c.image for tag,v in ch if (c:=platform.area.CodeChunk.unpack(v)).load==0x46900000)
for i in (40,74,207,321,322,323,324,325,326,327,328,329,330):
 at=(i-1)*60
 print(i,[hex(x)for x in struct.unpack_from('>15I',tab,at+8)])
