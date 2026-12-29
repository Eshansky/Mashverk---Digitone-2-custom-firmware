from dnfw.mods import platform
from pathlib import Path
import json
p=Path(__file__).resolve().parent
sy=json.loads((p/'cf/hw41/symbols.json').read_text())
lo=sy['gr_allowed'];hi=sy['gr_visible']
z,=[platform.area.CodeChunk.unpack(v)for tag,v in platform.split((p/'cf.bin').read_bytes())[1] if tag==platform.area.CODE and (a:=platform.area.CodeChunk.unpack(v)).load<=lo<a.load+len(a.image)]
(p/'gr144.bin').write_bytes(z.image[lo-z.load:hi-z.load])
