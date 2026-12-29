"""Build from the released HW117. The single allowed edit is two peak entries in SHARC memory."""
import csv,struct,hashlib
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.waverider import dsp as D
from dnfw.perc import costs as C
from dnfw.image import bootstream as bs
from dnfw.osport.port import assemble
from dnfw import safety
from build94 import STOCK
import build117 as ref
assert __debug__
p=Path(__file__).resolve().parent
old=p.parents[2]/'builds/HW117/DN2-HW117-OS1.11.syx'
sha=lambda buf:hashlib.sha256(buf).hexdigest()
digest=sha(old.read_bytes())
assert digest=='9db2f54a2077b2829aca74055bcbf1c0d655e925838bacb1f6a3f997ff400781'
before=load(old.read_bytes()).container
cf=before.find(3).unpack();dsp=before.find(7).unpack()
assert cf==(ref.p/'cf.bin').read_bytes() and dsp==(ref.p/'final7.bin').read_bytes()
loc=D.dm_to_load(D.GRAN_STATE_DM+0x700)
guard=D.WORST_DDR+C.MNM_BASE*4
assert guard==ref.guard and C.WORDS>=C.MNM_BASE+18
address=guard+16*4
assert struct.unpack('<II',bs.read_span(dsp,address,8))==(12000,14000)
def calibrate():
 peaks=ref.calc()
 for file in ('calibration','edge','poly','grid','stress'):
  name=file+'.csv'
  raw=(ref.p/name).read_bytes()
  assert raw==(old.parent/'checks'/name).read_bytes()
  if file in ('calibration','edge'):
   assert raw==(ref.p/'recheck'/name).read_bytes()
  else:
   for row in csv.DictReader(raw.decode().splitlines()):
    k={'VECTOR':16,'SPECTRAL':17}.get(row['machine'])
    if k:peaks[k]=max(peaks[k],int(row['peak_voice']))
 assert peaks=={16:6815,17:5878}
 return (peaks[16],peaks[17])
def check(out):
 main=out.find(3).unpack();sh=out.find(7).unpack()
 assert main==cf and len(sh)==len(dsp)
 assert all(out.find(k)==before.find(k)for k in (2,3,4,5,8))
 assert ref.cftable(main)==struct.unpack('<18I',bs.read_span(sh,loc,72))==ref.weights()
 assert ref.weights()[16:]==(8519,7348)
 assert struct.unpack('<II',bs.read_span(sh,address,8))==calibrate()
 restored=bytearray(sh);bs.write_span(restored,address,struct.pack('<II',12000,14000))
 assert bytes(restored)==dsp
 assert bytes.fromhex('0c8000055f006394') in main
 print('HW117 -> HW118 only raw peaks:',hex(address),'12000 -> 6815, 14000 -> 5878')
 print('Restored payload byte-exact. Fixed weights 8519/7348, all coefficients, 352000 and ColdFire unchanged PASS')
if __name__=='__main__':
 print('HW117',digest)
 data=bytearray(dsp);bs.write_span(data,address,struct.pack('<II',*calibrate()))
 raw=assemble(STOCK.read_bytes(),cf,D._finish(data));out=load(raw).container
 check(out);assert out.find(7).unpack()==bytes(data)
 ok,details=safety.report(safety.preflight(load(STOCK.read_bytes()),raw));print(details);assert ok
 (p/'stage').mkdir(exist_ok=True)
 pkg=p/'stage/DN2-HW118-OS1.11.syx';pkg.write_bytes(raw)
 (p/'stage/SHA256SUMS').write_text(sha(raw)+'  '+pkg.name+'\n')
 (p/'cf.bin').write_bytes(cf);(p/'final7.bin').write_bytes(data)
 print(pkg.name,len(raw),sha(raw),'preflight PASS')
