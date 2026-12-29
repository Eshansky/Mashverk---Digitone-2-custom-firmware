from op4_test import *
import sys
ver=sys.argv[1]
image=load(Path(f'../builds/{ver}/DN2-OP4-{ver}-OS1.11.syx').read_bytes()).container.find(7).unpack()
memory=sharcldr.LoadedMemory.from_stream(image)
def render(v):
 def observe(st):
  def f(i):return struct.unpack('<f',struct.pack('<I',word(st,dsp.MNM_RENDER_DM+i*4)))[0]
  print('fm',round(f(41),3),'levels',[round(f(66+10*i),3) for i in range(4)],end=' ')
 return play(memory,v,2,inspect=observe)[0]
for algo in [0,9,7]:
 v=bytearray(patch)
 v[0]=algo;v[1]=0;v[4]=64;v[5]=100;v[7]=2
 for i in range(4):
  v[8+8*i:16+8*i]=bytes([0,3+4*i,64,100,0,85,127,64])
 print('algo',algo+1,flush=True)
 x=render(v);print('full',max(x),flush=True)
 for j in [19,27,35,5]:
  w=v.copy();w[j]=0
  y=render(w)
  delta=max(abs(a-b) for a,b in zip(x,y))
  print('mute',j,'delta',round(delta,7),flush=True)
  assert (delta>0.001) != (j==5 and algo==7)
