from a100 import *
stream=np.frombuffer((TEST/'irq100.bin').read_bytes(),dtype='>u2').reshape((64,16))
s=fresh()
x=np.random.default_rng(1024).uniform(-.25,.25,(16,32)).astype('f')
for i,line in enumerate(stream):
 out=render(s,line,x)
 assert np.isfinite(out).all()
 for t,w in enumerate(line):
  if i<38:
   start=21 if t%2==0 and i>=21 else 0
   if i<start+7:
    assert not state(s,t,2) and np.array_equal(out[t],x[t])
   else:
    assert state(s,t,2)
    assert [state(s,t,11+j)for j in range(8)]==[int(stream[start+(j+1)%8,t])&255 for j in range(8)]
  elif i>=51:assert not state(s,t,0) and np.array_equal(out[t],x[t])
print('CF interrupt stream to SHARC, exact parameter transactions, no partial settings on eight reassignments, FX returned to dry PASS')
