import sys,hashlib,shutil,subprocess,re
from pathlib import Path
p=Path(__file__).resolve().parent
root=p.parents[2]
out=root/'builds'/'HW113a'
stage=p/'package113a'
checks=stage/'checks'
checks.mkdir(exist_ok=True,parents=True)
fw=p/'stage'/'DN2-HW113a-OS1.11.syx'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
digest=sha(fw)
assert __debug__ and digest=='fdaa88e0515cf6c24e14818bcd8a3db2d96777fe170c2e709fe64d43a8dd24b9'
assert digest==(p/'stage/SHA256SUMS').read_text().split()[0]
for src in [fw,root/'builds/HW109/TWIN-TEST.wav']+[p/f for f in ('TWIN-Bank.command','enable.py','README-RU.md','selectors.png','cz-west.png','pages.png','bank.png','before-after.png','examples.png','continuation.png','Digitone-II-HW113a-RU.pdf')]:
 shutil.copy2(src,stage/src.name)
(stage/'TWIN-Bank.command').chmod(0o755)
subprocess.run(['bash','-n','TWIN-Bank.command'],cwd=stage,check=True)
subprocess.run([sys.executable,'-B','-c','import enable;assert enable.READ==b"TWIN109?"'],cwd=stage,check=True)
logs='build isolation linked matrix checkart manual caption112 check111 compare111 integration111 verify107 boot-sharc kit locks ui109 buttons restart64'.split()
if 'publish' in sys.argv:logs+=['zero','irqbridge']
for name in logs:
 src=p/(name+'.log')
 text=src.read_text()
 assert 'Traceback' not in text and 'AssertionError' not in text,name
 if name!='build':assert 'PASS' in text,name
 if name in 'build checkart isolation linked matrix caption112 check111 compare111 integration111 verify107 boot-sharc zero'.split():assert digest in text,name
 if name=='build':assert '21/21' in text
 if name=='isolation':assert 'Whole ColdFire image equals HW113' in text
 if name=='matrix':assert 'Ten remaining icons' in text
 if name=='checkart':assert 'Native CZ 162 pixels' in text and 'Native WEST 153 pixels' in text
 if name=='manual':assert 'Monochrome 57/57 PASS' in text
 if name=='zero':assert 'UI boot PASS' in text
 if name=='irqbridge':assert '12000 original samples bit-exact' in text
 shutil.copy2(src,checks/src.name)
files=sorted([f for f in stage.rglob('*') if f.is_file() and f.name!='SHA256SUMS'],key=lambda f:(f.name!=fw.name,f.name))
(stage/'SHA256SUMS').write_text(''.join(sha(f)+'  '+str(f.relative_to(stage))+'\n' for f in files))
subprocess.run(['shasum','-a','256','-c','SHA256SUMS'],stdout=subprocess.DEVNULL,cwd=stage,check=True)
print('Verified',len(files),'files,',len(logs),'test logs. SHA256',digest)
if 'publish' in sys.argv:
 for ref in re.findall(r'\]\(([^)]+)\)',(stage/'README-RU.md').read_text()):
  assert (stage/ref).is_file(),ref
 assert not out.exists()
 stage.rename(out)
 assert sha(out/fw.name)==digest
 print(out/fw.name)
