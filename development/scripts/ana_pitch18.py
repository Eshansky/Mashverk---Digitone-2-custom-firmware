from ana_test import *
def sample(v,n):
 rows=[]
 def capture(st):
  def f(k):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*k)))[0]
  rows.append([f(35)*48000,f(37),f(147)])
 x,t=play(mem,v,n,capture=capture)
 return x,rows
v=w.defaults.copy();v[29]=0
x,rows=sample(v,22)
dry=v.copy();dry[30]=0
y,a=sample(dry,22)
dry[26]=0
z,b=sample(dry,22)
assert [r[0] for r in rows]==[r[0] for r in a]==[r[0] for r in b]
assert x[:384]==y[:384] and x[512:]!=y[512:]
print('DFT=0, oscillator Hz',min(r[0] for r in rows),max(r[0] for r in rows),'PW range',rows[0][1],rows[-1][1])
print('chorus detune cents',1200*math.log2(1-(rows[-1][2]-rows[0][2])/(21*32)))
