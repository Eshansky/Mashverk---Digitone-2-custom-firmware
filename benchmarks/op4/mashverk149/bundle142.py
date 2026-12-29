from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import hashlib,re
base=Path(__file__).resolve().parent
dst=base.parents[2]/'builds'/'HW143'
hash_,filename=(dst/'SHA256SUMS').read_text().split()
assert hashlib.sha256((dst/filename).read_bytes()).hexdigest()==hash_
assert (dst/filename).read_bytes()==(base/'stage'/filename).read_bytes()
for md in ['README-RU.md','CHECKS-RU.md']:
 for link in re.findall(r'\]\(([^)]+)\)',(dst/md).read_text()):assert (dst/link).is_file(),link
file=dst/'DN2-HW143.zip'
with ZipFile(file,'w',compression=ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(dst.rglob('*')):
  if f.is_file() and f!=file and not f.name.startswith('.'):z.write(f,'HW143/'+str(f.relative_to(dst)))
with ZipFile(file) as z:
 assert z.testzip() is None
 assert z.read('HW143/'+filename)==(base/'stage'/filename).read_bytes()
 print('PASS',len(z.namelist()),file,file.stat().st_size,hash_)
