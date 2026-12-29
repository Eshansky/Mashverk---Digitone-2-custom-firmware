from a100 import *
stream=np.frombuffer((TEST/'flow105.bin').read_bytes(),dtype='>u2').reshape((-1,16))
s=fresh()
for i,line in enumerate(stream):
 x=np.broadcast_to((.2*np.sin(np.arange(32*i,32*i+32)*.12)).astype('f'),(16,32)).copy()
 out=render(s,line,x)
 assert np.isfinite(out).all()
 for t,w in enumerate(line):
  if i<7:assert not state(s,t,2)
  else:
   assert state(s,t,2)
   start=(i-7)//8*8
   assert [state(s,t,11+j) for j in range(8)]==[int(stream[start+((j+1)&7),t])&255 for j in range(8)]
print('80 changing CF interrupts to SHARC, Tape and Reverse, 16 simultaneous voices, complete parameter updates only, finite audio PASS')
