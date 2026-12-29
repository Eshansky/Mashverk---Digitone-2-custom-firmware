from bench135 import *
from kernel import sw
from spread140d import SP
import struct,math
def tag(i):return 0x80 if i==4 else 0x4000|((i>>1)<<9)|((i&1)<<7)
def floats32(a):return np.asarray(a,dtype='<f4').view('<u4')
def check():
 x=setup135();data=[];ctrl=[0,-63,63,-31,31,-63,63,-63,63,-63,63,0,-63,63,0,0];n=len(ctrl);events=[];costs=[]
 rate=48000;fc=375
 times=np.arange(8192)/rate
 # Independent tones per small group. The input is the unshifted reference
 # first-order pole output at each test frequency.
 freq=[375,375,375,375,375,187.5,187.5,750,750,3000,3000,375,375,375,375,375]
 src=[np.sin(times*math.tau*z)*.1/np.sqrt(1+(np.tan(np.pi*z/rate)/np.tan(np.pi*fc/rate))**2) for z in freq]
 def hook(s,ins):
  if s.pc==sw(SIDE):
   events.append(j)
   for l in range(n):
    for ch in (0,1):
     for k,v in enumerate(floats32(src[l][j*32:j*32+32])):
      s.mem.w(0x257ee8+l*256+128*ch+k*4,int(v) if l<12 or l%2==ch else 0)
  if s.pc==0x1c1f9f:data.append(floats(x,0x257ee8,n*64).reshape(n,2,32))
 x.s.on_insn=hook;x.s.on_insn_pcs={sw(SIDE),0x1c1f9f}
 for j in range(176):
  f=e.frame(min(j,63),n=n,note=57,trig=False)
  for t in range(n):f.param(t,67,round(256*14*math.log2(fc/32)))
  setup(f,min(j,63))
  if j<16:f.put(2570,tag(j)|(ctrl[j]&127))
  if 144<=j<160:f.put(2570,tag(j-144))
  costs.append(x.go(f.to_bytes())*.00015)
  assert not (x.r(G.BLOWN_COUNT)|x.r(G.SKIPMASK))
 assert len(data)==len(events)==176,(len(data),len(events))
 block=np.transpose(data,(1,2,0,3)).reshape(n,2,-1)
 q=block[:,:,64*32:128*32]
 def rms(x):return np.sqrt(np.mean(x.astype(float)**2,axis=-1))
 db=20*np.log10(rms(q[:12])/(.1/np.sqrt(2)))
 print('dB vs unfiltered source',db.round(3),'cost max',max(costs))
 assert np.array_equal(q[0,0],q[0,1])
 for t in (1,3,5,7,9):
  assert np.allclose(q[t,0],q[t+1,1],atol=1e-6) and np.allclose(q[t,1],q[t+1,0],atol=1e-6)
  assert db[t,0]>db[t,1] and db[t+1,1]>db[t+1,0]
 assert abs(db[5,1]+3.01)<.04 and abs(db[7,0]+3.01)<.04
 for t in range(12,16):assert np.max(abs(block[t,1-t%2]))==0
 assert all(np.array_equal(block[t,0,161*32:],block[t,1,161*32:]) for t in range(12))
 print('PASS TPT corner at 187.5 and 750 Hz from 375 Hz, sign reversal, bypass, stereo isolation')
if __name__=='__main__':check()
