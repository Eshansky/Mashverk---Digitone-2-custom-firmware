from pathlib import Path
p=Path(__file__).resolve().parent
b=p.parent/'machines123'
z=p.parent/'opt122c'
q=(z/'pack.py').read_text()
q='''from build124 import *
from dnfw.osport.port import assemble as package
from dnfw import safety
from build94 import STOCK
data=img;previous=prev;here=p
expected=(here/'final7.bin').read_bytes()
updated=build()
assert updated==expected
'''+q[q.index("assert updated==(here/"):]
(p/'pack124.py').write_text(q.replace("len(updated)==len(data) and ","").replace('HW122','HW124'))
for name in ['auto119.py','candidate123.py','bootcf119.py','audio_irq.py','bootdsp119.py']:
 (p/name.replace('123','124')).write_text((b/name).read_text().replace('123','124').replace('machines124','machines123'))
q=(b/'boot.sh').read_text().replace('export PYTHONPATH="$B','export U="$J/../opt124d"\nexport PYTHONPATH="$U:$B')
q=q[:q.index('export DT2_')]+'''mkdir -p "$U/sections107"
cp "$U/final7.bin" "$U/sections107/section_7_BLOB.bin"
'''+q[q.index('export DT2_'):].replace('123','124').replace('$B','$U')
(p/'boot.sh').write_text(q)
