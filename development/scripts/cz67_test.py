from cz17_test import *
old=sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw67/op4.bin').read_bytes())
original=w.raw
def compare(v):
 def prior(i,x):
  if i==7:return 1<<8
  if i==5:return ((x-12)*120+24)//48<<8
  return original(i,x)
 w.raw=prior
 try:a=play(old,v,4)[0]
 finally:w.raw=original
 b=play(mem,v,4)[0]
 assert a==b,(a[:4],b[:4])
for line in range(4):
 v=w.defaults.copy();v[2]=line
 compare(v)
print('XMOD 0, INT 0 identical on all four LINE modes')
def test(t):
 v=w.defaults.copy()
 v[2]=t;v[10]=0;v[11]=110;v[16]=v[24]=99
 levels=[]
 for x in (0,64,127):
  v[7]=x
  y,_=play(mem,v,3);levels.append(y)
 assert len(set(map(tuple,levels)))==3
 print('A muted, LINE',t,'delta',max(abs(a-b) for a,b in zip(levels[0],levels[2])))
for t in [1,2,3]:test(t)
for i in [0,12,24,36,48,60,72]:
 v=w.defaults.copy();v[5]=i;v[6]=60
 def freq(st):
  def inc(j):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+4*j)))[0]
  ratio=inc(69)/inc(68)
  assert abs(ratio/2**((i-36)/12)-1)<.001,ratio
  print('INT',i-36,ratio)
 play(mem,v,1,capture=freq)
print('CZ67 PASS')
