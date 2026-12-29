from vtest import *
from pathlib import Path
import json,sys
p=Path(__file__).resolve().parent
init127=[64,0,0,64,0,0,0,104]
im=e.sf.image_from_sec7((p/'final7.bin').read_bytes())
def new():return e.sf.Frame(im,p/'final.snap.gz',cls=cm.CSim)
def put(x,j,samples,gain=1):
 m=x.s.mem
 assert len(samples)%2048==0 and 0<len(samples)<=131072
 words=np.array(samples,dtype='<i2').view('<u4')
 for i,v in enumerate(words):m.w(0x8a000000+262144*j+4*i,int(v))
 m.w(0x200e8c00+8*j,len(samples)//2048)
 m.w(0x200e8c04+8*j,int(np.array(gain*32768/32767,dtype='<f4').view('<u4')))
def tone():
 return np.rint(32767*np.sin(2*np.pi*np.arange(2048)/2048)).astype(np.int16)
def loadtest():
 for n in (1,4,8,12,16):
  x=new();put(x,127,np.concatenate([tone(),-tone()]));cost=[];audio=[];sk=0
  for b in range(100):
   a,r,s=render(x,18,b,n,params=[64,127,0,64,0,0,0,104],note=57)
   audio.extend(a[0]);sk|=s;cost.append(r*.00015)
   if b in [0,6] and n==1:print('out',a[0][:5],a[0].max(),hex(x.s.mem.r(0x200bf028)),hex(x.s.mem.r(0x200bf02c)))
  hz=np.argmax(abs(np.fft.rfft(np.hanning(len(audio))*audio,48000)))
  print(n,'voices',np.mean(cost[32:]),max(cost[32:]),max(cost),sk,hz,max(map(abs,audio)),np.sum(np.any(a,axis=1)),flush=True)
  assert hz in range(215,226)
if __name__=='__main__':loadtest()
