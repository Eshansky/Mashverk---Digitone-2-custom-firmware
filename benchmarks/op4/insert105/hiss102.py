"""Offline residual and envelope test with the exact HW102 section."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()))
sys.path.append(str(Path('../music/Snowglass/.audiolibs').resolve()))
import numpy as np, dn2frame as sf, simc, dsp97 as d
TEST=Path(__file__).resolve().parent
exec('def render'+(TEST/'acoustic.py').read_text().split('def render',1)[1].split('if __name__')[0])
a=simc.CSim(sf.image_from_sec7((TEST.parent/'insert102/cf/op4.bin').read_bytes()))
for i in range(16):a.mem.w(d.z.P.BUFFERS+4*i,0x284000+128*i)
def probes():
 step=np.arange(32)
 for j in range(2250):
  t=step+32*j-1024
  x=.04*np.sin(t*2*np.pi*250/48000.) * (t>=0) * np.exp(-np.maximum(t-16000,0)/3500.) * (t<48000)
  x=np.tile(x,(16,1))
  x[4:8]=.1*(t>=0)*(t<48000)
  x[8:12]=0
  x[12:]=.4*np.sin(t*2*np.pi*50/48000.)*(t>=0)*(t<48000)
  v=[0x4100|((j%8)<<9)|[0,0,0,0,0,0,[0,32,64,127][i%4],127][(j+7)%8] for i in range(16)]
  yield render(a,v,x)
z=np.concatenate(list(probes()),axis=1)[:,1024:].astype(float)
assert np.isfinite(z).all()
def db(y):return round(float(10*np.log10(max(np.mean(y**2),1.e-20))),2)
for j in [0,4,8,12]:
 r=z[j+3]-z[j]
 m=r[1024:16000]
 power=abs(np.fft.rfft(m))**2
 print('source',j,'residual rms dBFS',db(m),'peak dBFS',db(abs(m).max()), 'decay 0.6s',db(r[28800:30000]),'tail after 250 ms',db(r[60000:]),'above 10k fraction',round(float(power[round(len(m)*10000/48000):].sum()/max(1e-20,power.sum())),3))
print('silence',abs(z[8:12]).max())
