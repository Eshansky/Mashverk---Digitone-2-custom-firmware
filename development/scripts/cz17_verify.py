from cz17_test import *
from dnfw.cz import live as ref
T=ref.tables()
a=dsp.MNM_RENDER_DM
def value(st,k):
 return struct.unpack('<f',struct.pack('<I',word(st,a+4*k)))[0]
v=w.defaults.copy()
assert not any(play(mem,v,1,trigs=())[0])
v[4]=48;v[8]=127;v[12]=0;v[16]=99;v[14]=1;v[15]=2
v[24]=v[25]=99;v[28]=v[29]=0
rows=[]
def capture(st):
 rows.append([word(st,a+512+4*k) for k in (6,7,11)]+[value(st,74),value(st,75)])
pcm,t=play(mem,v,8,off=5,trigs=(0,7),capture=capture)
print('A/B sustain, off, retrigger',rows)
assert rows[4][:3]==[0,1,0] and rows[5][:3]==[1,2,1] and rows[7][:3]==[0,1,0]
assert rows[4][3]==1 and rows[4][4]==0
def measure(st):
 ph=value(st,128)-value(st,68)
 if ph<0:ph+=1
 d=value(st,74);y=value(st,76)
 expected=ref.wave(v[0],ph,d,T)
 errors.append(abs(expected-y))
for i in range(8):
 v[0]=i;errors=[]
 play(mem,v,5,capture=measure)
 print(ref.WAVES[i],max(errors))
 assert max(errors)<.004
for j in range(8,33):
 v[0]=j;v[1]=40-j;v[3]=j%3
 def pair(st):
  for i in range(2):
   assert tuple(word(st,a+4*(64+2*i+k)) for k in (0,1))==w.pairs[v[i]]
 x,t=play(mem,v,1,capture=pair)
 assert any(x)
print('All 33 pairs per line and modulation modes checked')
for j in range(4):
 v[2]=j;v[3]=0;v[15]=0;v[28]=99;v[0]=1;v[1]=5
 x,t=play(mem,v,2);print('route',j,max(map(abs,x)))
for v in ([0]*40,w.top):
 x,t=play(mem,v,3);print('extreme',max(map(abs,x)))
