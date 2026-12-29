from pathlib import Path
import math,struct,sys
import synth_lab as lab
import live77_dsp as z
import diff54 as df
import sharc_dn2_fixups as fx
from sharc_waverider_voice import poke,word
from dnfw.firmware.load import load
fx.bind('../emulator/digikit-6f812e9/tools')
data=load(Path('../builds/OP4-HW81-candidate.syx').read_bytes()).container.find(7).unpack()
assert data==Path('../benchmarks/op4/op4.bin').read_bytes()
r=lab.sharc_run.Runner(lab.sharcldr.LoadedMemory.from_stream(data),z.CTRL,regs={'M6':1,'M14':1,'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
def get(a):return word(r.state,a) or 0
def put(a,x):poke(r.state,a,x)
def fget(a):return struct.unpack('<f',struct.pack('<I',get(a)))[0]
def fput(a,x):put(a,struct.unpack('<I',struct.pack('<f',x))[0])
def run(a,end):
 r.state.pc_sw=a
 status,pc,n=fx.run(r,80000,fx.Fixups(),[end])
 assert pc==end,(status,hex(a),pc,n)
 return n
def packet(v):
 put(0x25ce94,v<<16);put(0x25ce98,0x4500)
 run(0x1c2e81,0x1c2e84)
 val=r.state.uregs[fx.UREG_CODES['R0']].value
 assert val==(0x45000000|(v&256)),(hex(v),hex(val))
for ping in [0,256]:
 for k in [0,1,63,64,100,127]:
  packet(ping|(0x4400|k if k else 0))
  assert get(df.CTRL)==k and not get(z.BRAKE)
  packet(ping|0x8000|((k&63)<<9)|((k&64)<<1)|(127-k))
  assert get(df.CTRL)==127-k and get(z.BRAKE)==k,(k,get(z.BRAKE),get(df.CTRL))
print('Decoded DIFF, ping and BRK',flush=True)
def colour(mask,value):
 for j,tag in enumerate([1,2,3,5]):
  packet(0x8000)
  m=(mask>>(j*4))&15
  packet((tag<<12)|((m&14)<<8)|((m&1)<<7)|value)
 for i in range(16):
  assert get(z.COLOUR+4*i)==(value if mask&(1<<i) else 0)
def tone(k,mask):
 colour(mask,k)
 for i in range(16):
  p=0x284000+i*128
  put(z.P.BUFFERS+4*i,p)
  for j in range(32):fput(p+j*4,1.0 if i%2==0 else (-1.)**j)
 n=run(z.FILTER,z.D.SMP_SW)
 for i in range(16):
  vals=[fget(0x284000+i*128+j*4) for j in range(32)]
  assert all(math.isfinite(x) and abs(x)<6 for x in vals),(k,i,vals[:4])
  if not mask&(1<<i):assert all(abs(x)==1 for x in vals)
 return n, fget(0x284000+31*4),fget(0x284000+63*4)
print('Filter pairs',tone(24,0x5557),tone(24,0x5557),flush=True)
for k in (38,90):
 packet(0);run(z.FILTER,z.D.SMP_SW)
 for i in range(4):n,dc,hi=tone(k,0xffff)
 print('Filter 16 voices',k,n,dc,hi,flush=True)
 assert abs(dc-(k<64))<.13 and abs(abs(hi)-(k>64))<.13
packet(0);run(z.FILTER,z.D.SMP_SW)
assert get(z.ACTIVE)==0
stop=z.MAIN+(len(z.parts()[-1][1])-24)//2
def brake(a):
 put(z.BRAKE,a)
 return run(z.D.PVMIX_SITE_SW,stop)
print('neutral',brake(0),flush=True)
# Independent sample-by-sample oracle for initial hold, speed change,
# release, read-head transition, wrapped DDR and full stop.
for start,speed,lag,bd,amt in [(0,0,0,9,127),(0,0,0,9,46),(65530,16800,(z.SPAN+2000)*32768,2,65),
 (65533,20000,(z.SPAN+z.FADE-5)*32768,2,78),(65438,32768,300*32768,2,127)]:
 pos=start
 put(z.SPEED,speed);put(z.WPOS,pos*4);put(z.LAG,lag);fput(z.WET,float(bool(speed)))
 def sample(t,c):return .5*math.sin((t+19*c)*(.077+.09*c))
 def read(t,d,c):
  ft=(d&32767)/32768;x=t-(d>>15)
  return sample(x,c)*(1-ft)+sample(x-1,c)*ft
 for b in range(bd):
  speed+=max(-64,min(64,int(amt*32768/127)-speed))
  gain=min(1.,(32768-speed)/4096)
  expected=[]
  for j in range(32):
   exp=[]
   for c in (0,1):
    fput(z.MIX_BUF+128*c+j*4,sample(pos,c))
    if b==0 and start:
     for tap in ([0,z.SPAN] if lag>=z.SPAN<<15 else [0]):
      for h in [0,1]:
       off=pos-(lag>>15)+tap-h
       fput(z.RING+4*(c*z.N+(off%z.N)),sample(off,c))
    y=read(pos,lag,c)
    if lag>=z.SPAN*32768:
     alpha=(lag/32768-z.SPAN)/z.FADE
     y=y*(1-alpha)+read(pos,lag-z.SPAN*32768,c)*alpha
    exp.append(y*gain)
   expected.append(exp)
   pos+=1
   lag+=speed
   if lag>=(z.SPAN+z.FADE)*32768:lag-=z.SPAN*32768
  n=brake(amt)
  assert get(z.SPEED)==speed and get(z.LAG)==lag and get(z.WPOS)==pos%z.N*4,(get(z.SPEED),speed,get(z.LAG),lag,get(z.WPOS))
  for j in range(32):
   for c in (0,1):
    x=fget(z.MIX_BUF+128*c+j*4)
    if not start or b==0:assert abs(x-expected[j][c])<2e-6,(start,b,j,c,x,expected[j][c])
 print('BRK',amt,speed,n,flush=True)
 for j in range(32):brake(0)
 assert not any(get(a) for a in [z.LAG,z.SPEED,z.WPOS,z.WET])
print('All stereo checks passed')

# Continuous full throw on the candidate opcode stream then return to
# live. Check the two channels separately, including the first 32 samples.
for a in (z.WPOS,z.SPEED,z.LAG,z.WET):put(a,0)
def tone(k,ch):
 return (.6 if ch==0 else .31)*math.sin((.081 if not ch else .133)*k)
worst=0
for b in range(546):
 amt=127 if b<513 else 0
 for j in range(32):
  for ch in [0,1]:fput(z.MIX_BUF+128*ch+4*j,tone(32*b+j,ch))
 brake(amt)
 v=min(512,b+1)*64
 if b<513:assert get(z.SPEED)==v,(b,get(z.SPEED),v)
 for j in range(32):
  t=32*b+j
  d=min(511,b)
  lag=d*(d+1)/32+j*v/32768
  for ch in range(2):
   x=fget(z.MIX_BUF+128*ch+4*j)
   if b<513:
    t1=t-int(lag);a=lag-int(lag)
    expect=((1-a)*tone(t1,ch)+a*tone(t1-1,ch))*min(1,(32768-v)/4096)
   else:expect=tone(t,ch)*min(1,((b-513)*32+j+1)/1024)
   worst=max(worst,abs(expect-x))
   assert abs(expect-x)<3.e-6,(b,j,ch,expect,x)
assert get(z.WET)==get(z.WPOS)==get(z.SPEED)==0
print('Full stop and return, 546 blocks, worst error',worst)
