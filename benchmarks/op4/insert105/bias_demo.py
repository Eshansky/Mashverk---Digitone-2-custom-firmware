"""A single, identical isolated CHIP voice and METAL strike at each bias.
RMS match each processed audition of a source before concatenation.
"""
from a100 import *
import wave
s=fresh()
raw=np.load(TEST/'dry-voice105.npy')
assert raw.shape==(16,67200)
params=[[0,0,12,69,12,0,v,127] for v in (0,64,127)]*2
blocks=[]
for b in range(2116):
 x=np.zeros((16,32),'f')
 if b>=16:
  for i in range(6):x[i]=(.53 if i<3 else 1)*raw[7 if i<3 else 11,(b-16)*32:(b-15)*32]
 v=[word(2,p,b) for p in params]+[0]*10
 o=render(s,v,x)[:6]
 if b>=16:blocks.append(o)
res=np.concatenate(blocks,axis=1).astype(float)
segments=[]
for i,sound in enumerate(res):
 src='CHIP' if i<3 else 'METAL'
 # A short common output envelope emulates closing the amp after the held note.
 n=(57600 if i<3 else 33600)
 y=sound[:n].copy()
 y[-4800:]*=np.cos(np.linspace(0,np.pi/2,4800))**2
 y[:80]*=np.sin(np.linspace(0,np.pi/2,80))**2
 level=np.sqrt(np.mean(y*y))
 assert np.isfinite(y).all() and level>.0001
 y*= (.135 if i<3 else .077)/level
 print(src,'bias',params[i][6],'raw RMS',round(level,5),'scaled peak',round(abs(y).max(),4))
 segments.extend((y,np.zeros(14400+(14400 if i==2 else 0))))
demo=np.concatenate(segments)
demo*=.78/max(.78,abs(demo).max())
path=TEST/'Tape-BIAS-0-64-127.wav'
with wave.open(str(path),'wb') as w:
 w.setparams((1,2,48000,0,'NONE','not compressed'))
 w.writeframes(np.rint(demo*32767).astype('<i2').tobytes())
with wave.open(str(path),'rb') as w:
 assert w.getnframes()==len(demo) and w.getframerate()==48000
 print('48 kHz PCM, seconds',w.getnframes()/48000,'peak',abs(demo).max(),'PASS')
