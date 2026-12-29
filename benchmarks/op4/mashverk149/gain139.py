from pathlib import Path
from math import log10
s=Path(__file__).with_name('test138.py').read_text().split("if __name__==")[0]
s=s.replace('frames=112','level=64,frames=92').replace(' x=b.setup135()', ''' half(snd(1)+94,0x3947);half(snd(1)+96,level<<8)
 x=b.setup135()''').replace('    assert out[84+73*t+34]', '''    assert out[84+73*t+33]==level<<8
    assert out[84+73*t+34]''')
exec(s)
def rms(n):return np.sqrt(np.mean(group(2,5,level=n)[47:,0]**2,axis=(0,2)))
unit=rms(64);assert np.min(unit)>1e-4
for n,db in [(0,-24),(32,-12),(95,31*12/63),(127,12)]:
 v=rms(n)
 diff=20*np.log10(v/unit)
 print(n,db,diff,flush=True)
 assert np.max(np.abs(diff-db))<.02
print('PASS pre-FX input gain -24..+12 dB, L and R')
