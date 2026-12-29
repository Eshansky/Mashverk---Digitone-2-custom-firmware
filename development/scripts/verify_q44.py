from pathlib import Path
exec(Path('scripts/reso44.py').read_text().split('import cmath')[0])
import numpy as np
for cut in (64,88,120,127):
 for res in (0,32,64,96,112,127):
  n=48 if cut==64 else 16
  y=np.array(run(64,cut=cut,res=res,n=n))
  H=abs(np.fft.rfft(y*4,48000))
  q=.5+4*(res/127)**2
  gain=(cut/127)*(1-.29289322*(res/127)**4)
  ref=1 if q<.707107 else q/math.sqrt(1-.25/q**2)
  db=20*math.log10(H.max()/H[0])
  print(cut,res,round(db,3),round(20*math.log10(H[0]/(cut/127)),3),H.argmax(),flush=True)
  assert abs(db-20*math.log10(ref))<.08
  assert abs(H[0]/gain-1)<.01
print('Q PASS')
