from pathlib import Path
import json,hashlib
exec(Path(__file__).with_name("pages127.py").read_text().split('images=[]')[0])
print(file.name,hashlib.sha256(file.read_bytes()).hexdigest())
src=Path('scripts/lpg_page43.py').read_text()
ref=[]
for k in range(7):
 exec(src[src.index('page=0;'):src.index('assert stock')].replace("b'\\x06'",'bytes([k])').replace('24b0,6)','24b0,k)'))
 print('filter',k,stock)
 exec(src[src.index('words='):src.index('seen=[]')].replace('313a6,6)','313a6,k)'))
 words[stock[6]]=0
 u.mem_write(tmp+32,bytes(2048))
 pts=pixels(0x4006eabe)
 (y/('fltr-stock'+str(k)+'.json')).write_text(json.dumps(sorted(pts)))
 png('stock'+str(k),[pts],1,5)
 ref.append(pts)
png('stock',ref,2,3)
