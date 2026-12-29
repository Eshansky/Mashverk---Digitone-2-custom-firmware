"""Export only the tested local candidate. No device access."""
from release97 import TEST as z,CANDIDATE,sha256,Path,check
import tempfile,shutil,json
assert __debug__
target=Path('../builds/HW105').resolve()
alias=target.parent/'OP4-HW105-candidate.syx'
assert not target.exists() and not alias.is_symlink() and not alias.exists()
digest=sha256(CANDIDATE.read_bytes()).hexdigest()
assert digest=='db575eedb26253135c12bc971fad1bcea1b107bb695cc1614520419f4daf6165'
sums=CANDIDATE.parent/'SHA256SUMS'
assert sums.read_text().strip()==digest+'  '+CANDIDATE.name
prev=z.parent/'insert104'
proof={}
for item in ['app-frames.bin','cf/op4.bin','cf/tables.bin']:
 assert (prev/item).read_bytes()==(z/item).read_bytes()
 proof[item]=sha256((z/item).read_bytes()).hexdigest()
logs='audio_irq automatic boot-sharc cf104 cf105 chain100 check_audio controls105 cost1 cost8 cost16 cycle105 early encoder98 engines flow105 fresh-init fresh-page fresh-ui full100 handshake irq100 kits97 legacy102 live105 menu105 menucheck100 newui packet105 pairs105 path97 plock_next pulse release97 round100 route97 save105 scan105 stream105 stress105 zero'.split()
for name in logs:
 s=(z/(name+'.log')).read_text()
 ok={'release97':'21/21','fresh-page':'errors {}'}.get(name,'PASS')
 assert ok in s and 'Traceback' not in s and 'AssertionError' not in s,name
 if name in ['release97','automatic','early','zero','handshake','fresh-init','fresh-page','boot-sharc']:assert digest in s,name
assert 'HW104 decoder sees NONE' in (z/'save105.log').read_text()
assert '512 DEST fields' in (z/'save105.log').read_text()
def costs(path):
 return [json.loads(j)for j in path.read_text().splitlines()if j.startswith('{"')]
for n in [1,8,16]:
 a=costs(z/f'cost{n}.log')
 assert len(a)==(12 if n==16 else 6) and all(x['hw']==105 and not x['skip'] for x in a)
 assert a==[{**r,'hw':105} for r in costs(prev/f'cost{n}.log')]
packet=costs(z/'packet105.log')
assert [p['b'] for p in packet]==list(range(10))
assert all(p['hw']==105 and p['machine']==2 and p['n']==16 and p['anlg']==127 and not p['skip'] for p in packet)
assert packet[:3]==[p for p in a if p['machine']==2 and p['anlg']==127]
assert packet==[{**r,'hw':105} for r in costs(prev/'packet104.log')]
boot=z/'long-os.json'
r=json.loads(boot.read_text())
assert r['verdict']=='MAIN_OS_RUNNING' and r['arms'][0]['post_intro_instrs']>=410000000
assert Path(r['syx']).resolve()==CANDIDATE.resolve()
assert Path(r['snapshot']).resolve()==z/'105.snap'
check(CANDIDATE.read_bytes())
print('Test logs, image, SHARC, weight data and identical load for matched controls PASS')
if __name__=='__main__' and __import__('sys').argv[1:]==['export']:
 with tempfile.TemporaryDirectory(dir=target.parent) as temp:
  out=Path(temp)/'HW105';checks=out/'checks';checks.mkdir(parents=True)
  for f in CANDIDATE,sums,z/'README-RU.md':shutil.copy2(f,out)
  for name in logs:shutil.copy2(z/(name+'.log'),checks)
  for n in (1,8,16):shutil.copy2(prev/f'cost{n}.log',checks/f'hw104-cost{n}.log')
  shutil.copy2(boot,checks)
  (checks/'matching-hw104.json').write_text(json.dumps(proof,indent=2)+'\n')
  assert sha256((out/CANDIDATE.name).read_bytes()).hexdigest()==digest
  out.rename(target)
 alias.symlink_to('HW105/'+CANDIDATE.name)
 print('Verified package PASS',target/CANDIDATE.name,digest)
