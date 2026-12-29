from ana_test import *
def sample(v,n):
 rows=[]
 def capture(st):
  def f(k):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*k)))[0]
  rows.append([f(35)*48000,f(37),f(40)])
 x,t=play(mem,v,n,capture=capture)
 # Match the firmware's linear interpolation on the 1/16-octave pitch table.
 octaves=(60+w.raw(0,v[0])/256-64-69)/12
 k=math.floor(octaves*M.EXP2_STEPS)
 frac=octaves*M.EXP2_STEPS-k
 expected=440*((1-frac)*2**(k/M.EXP2_STEPS)+frac*2**((k+1)/M.EXP2_STEPS))
 for hz,*_ in rows:
  assert abs(1200*math.log2(hz/expected))<.01,(hz,expected)
  cents=1200*math.log2(hz/440)-(60+v[0]-64-69)*100
  assert abs(cents)<.61,(hz,cents)
 print('error vs display in cents',round(cents,4))
 print(v[0],v[1],rows[0],rows[-1],max(map(abs,x)),flush=True)
 return x
v=w.defaults.copy()
dry=sample(v,21)
v[14]=1
wet=sample(v,21)
assert wet[:384]==dry[:384] and wet[512:]!=dry[512:]
v[14]=0
original=h.set_mnm
def stale(*args):
 original(*args)
 h._half(M.frame_offset(48),66<<8)
h.set_mnm=stale
assert sample(v,4)==dry[:128]
for mdl in (0,1):
 v[5]=mdl
 v[2:5]=[0,127,0];v[6]=0
 for pw,pwm in [(0,127),(1,0),(127,0),(64,127)]:
  v[1]=pw;v[9]=pwm
  assert any(sample(v,5))==bool(pw)
for patch in ([0]*15,w.top):play(mem,patch,4)
print('ANA pitch, BND, PWM, pulse off, chorus and extremes OK')

for tune in (0,51.67,63.99,64.01,76,127):sample([tune]+w.defaults[1:],2)
