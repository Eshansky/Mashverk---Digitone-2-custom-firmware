from release107 import *
import json,re,shutil,hashlib,struct,wave
assert __debug__
digest=hashlib.sha256(CANDIDATE.read_bytes()).hexdigest()
assert digest=='38bdaf9f3f35136ba78378bd77de0cc5afb3270bc7dddaf095956b46ca943b5c'
assert (TEST/'stage/SHA256SUMS').read_text().split()[0]==digest
logs='build early zero automatic boot-sharc handshake verify ui knobs defaults kit locks test_rx test_rx_cold test_capacity test_drivers test_survey test_host play bridge slots64 timing mix audio_irq_cold handshake_cold irqbridge'.split()
for item in logs:
 s=(TEST/(item+'.log')).read_text()
 need={'build':'21/21','automatic':'HW105 audio frame comparison 128/128 identical','timing':'PASS','play':'Whole file, direction 63 118522 bit exact','mix':'4500 blocks, no skip'}.get(item,'PASS')
 assert need in s and 'Traceback' not in s and 'AssertionError' not in s,item
 if item in ('build','zero','early','automatic','boot-sharc','timing','handshake','verify'):assert digest in s,item
assert (TEST/'app-frames.bin').read_bytes()==(TEST.parent/'insert105/app-frames.bin').read_bytes()
results=[json.loads(v) for v in (TEST/'timing.log').read_text().splitlines() if v.startswith('{')]
assert len(results)==30 and not any(v['skip'] for v in results)
assert [v['load']for v in results if v['block']==2 and v['case'] in ('both','rx')]==[50.38,52.79,56.04,60.32,64.6,65.78]
dst=Path('../builds/HW107').resolve()
assert not dst.exists()
dst.mkdir()
(dst/'checks').mkdir()
for item in logs:shutil.copy2(TEST/(item+'.log'),dst/'checks')
for f in [CANDIDATE,CANDIDATE.parent/'SHA256SUMS',TEST/'README-RU.md',TEST.parent/'twin-lab/TWIN-TEST.wav',TEST/'TWIN-MAIN.wav']:
 shutil.copy2(f,dst)
for filename in re.findall(r'\]\(([^)]+)\)',(dst/'README-RU.md').read_text()):assert (dst/filename).is_file(),filename
assert (dst/CANDIDATE.name).read_bytes()==CANDIDATE.read_bytes()
with wave.open(str(dst/'TWIN-MAIN.wav'),'rb') as f:assert f.getnframes()==144000 and f.getnchannels()==2
print(dst,digest,'PASS')
