"""Drive the assembled insert from the stage image. 16 physical voices. No device I/O."""
from release97 import *
import dsp97 as d
import math,struct,sys
tools=Path('../local-tools/digitone-2-modding-skill-main/skills/digitone-2-modding-skill/scripts').resolve()
sys.path.insert(0,str(tools))
sys.path.append(str(Path('../music/Snowglass/.audiolibs').resolve()))
import dn2frame as sf, simc, numpy as np
from tuning import freq
data=load(CANDIDATE.read_bytes()).container.find(7).unpack() if CANDIDATE.exists() else (TEST/'cf/op4.bin').read_bytes()
image=sf.image_from_sec7(data)
def fresh():
 s=simc.CSim(image)
 for t in range(16):s.mem.w(d.z.P.BUFFERS+4*t,0x284000+128*t)
 return s
def render(s,v,x):
 assert x.shape==(16,32) and len(v)==16
 w=s.mem.w
 for t,q in enumerate(v):
  w(0x25c48c+298+146*t,int(q),2)
  for j,k in enumerate(x[t].astype('<f4').view('<u4')):w(0x284000+128*t+j*4,int(k))
 s.pc=d.PC
 st=s.run(max_insns=100000,until={d.z.FILTER})
 assert s.pc==d.z.FILTER and not s.hw_violations and not s.loopstk,(s.pc,st,s.hw_violations,s.loopstk)
 return np.array([s.mem.r(0x284000+4*j) for j in range(512)],dtype='<u4').view('<f4').reshape((16,32))
if __name__=='__main__':
 s=fresh()
 ctrl=[0x8000|127<<8|k for k in [113,13,113,13,113,13,113,13,113,13,113,13,113,13,63,63]]
 # Exact bins at +/-35 Hz measured on an integer number of seconds.
 f=np.repeat(np.array([60,127,250,440,1000,5000,18000,100]),2)
 delta=np.array([freq(x&255) for x in ctrl])
 print('Frequency test',delta,flush=True)
 assert np.all(delta==delta.round())
 mat=[]
 b0=s.icount
 for b in range(1875):
  x=.25*np.sin(2*np.pi*f[:,None]*(b*32+np.arange(32))/48000)
  z=render(s,ctrl,x)
  assert np.isfinite(z).all() and abs(z).max()<1
  assert np.array_equal(x[-2:].astype('f'),z[-2:])
  if b==0:
   print('First block instructions',s.icount-b0,'outputs',z[0,:5],x[0,:5],flush=True)
   assert not np.array_equal(x[0].astype('f'),z[0])
  mat.append(z)
 out=np.concatenate(mat,axis=1)[:,-48000:]
 spec=abs(np.fft.rfft(out,axis=-1))
 pk=spec.argmax(axis=-1)
 print('measured',pk,'expected',f+delta)
 assert np.all(pk==(f+delta))
 for i in range(14):
  a,b=spec[i,int(f[i]+delta[i])],spec[i,int(f[i]-delta[i])]
  ratio=20*np.log10(b/a)
  print(i,'in',f[i],'out',pk[i],'opposite dBc',round(ratio,2),'amplitude',round(a/6000,5))
  assert ratio<-40 and .98<a/6000<1.02
 print('Per-voice sign, spectrum, finite waveform, first block and zero-shift bypass PASS')
