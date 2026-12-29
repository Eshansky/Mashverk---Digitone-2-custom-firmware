from wave_test import *
import cmath
def grab(s):
 def fl(a):return struct.unpack('<f',struct.pack('<I',word(s,a)))[0]
 def table(a):return [fl(a+4*i) for i in range(32)]
 a=dsp.MNM_RENDER_DM
 captured.append((table(a+62*4),table(dsp.PI_SCRATCH_DM),fl(a+32*4),fl(a+23*4)))
def interp(t,p):
 z=(p%1)*32;j=int(z)
 return t[j]+(t[(j+1)%32]-t[j])*(z-j)
for x in [127,0,64,96,23]:
 v=w.defaults.copy();v[6]=x;v[13]=v[17]=0
 captured=[]
 pcm,steps=play(mem,v,10,capture=grab)
 t,q,inc,shift=captured[0]
 assert abs(shift/inc-(x-64)/(126 if x>=64 else 128))<1e-6
 # Independent DFT of the dry table.
 spec=[sum(u*cmath.exp(-2j*math.pi*k*i/32) for i,u in enumerate(t))/32 for k in range(16)]
 expected=[2*sum((z*cmath.exp(2j*math.pi*k*i/32)).imag for k,z in enumerate(spec)) for i in range(32)]
 qe=max(abs(a-b) for a,b in zip(q,expected))
 dc=0;ref=[]
 for i in range(1,len(pcm)+1):
  a=i*inc;b=math.tau*i*shift
  s=interp(t,a)*math.cos(b)-interp(expected,a)*math.sin(b)+math.sin(math.tau*a)*v[7]/127*.53
  s-=dc;dc+=.003*s;ref.append(max(-.94,min(.94,s*.54)))
 err=max(abs(a-b) for a,b in zip(pcm,ref))
 print(x,inc,shift,qe,err,pcm[:2],ref[:2],flush=True)
 assert not x==64 or shift==0
 assert not shift or qe<.0001
 assert err<.002
 if x==127:
  def dry(fund):
   v[7]=fund;captured.clear()
   y,_=play(mem,v,4,capture=grab);return y,captured[0][0]
  a,u=dry(0);b,z=dry(127)
  assert u==z and max(map(abs,a))>.01 and max(abs(i-j) for i,j in zip(a,b))>.08
print('FUND independent, SHIFT DFT OK')
