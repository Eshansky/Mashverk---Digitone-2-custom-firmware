"""Build ColdFire (BE) slicing-by-four tables from the existing bytewise CRC."""
from pathlib import Path
import re
p=Path(__file__).resolve().parent
table=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',(p/'crc.inc').read_text())]
assert len(table)==256
parts=[]
row=table
for _ in range(4):
 vals=[int.from_bytes(v.to_bytes(4,'little'),'big') for v in row]
 parts.append('{\n'+''.join('    '+','.join('0x%08xu'%v for v in vals[j:j+8])+',\n' for j in range(0,256,8))+'},\n')
 row=[table[v&255]^(v>>8) for v in row]
(p/'crc_words133.inc').write_text(''.join(parts))
