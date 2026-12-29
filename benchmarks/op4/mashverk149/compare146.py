from candidate129 import *
from dnfw.mods import platform
from dnfw import bootanim
from mashmark import ink,version,N
from brand146 import wordframe
from dnfw.mods import bootscreen
old=p.parent/'nw146'
mark=(p/'cf.bin').read_bytes()
base=(old/'cf.bin').read_bytes()
assert load(syx.read_bytes()).container.find(3).unpack()==mark
assert (p.parent/'wt145/final7.bin').read_bytes()==dsp
print('SHARC matches HW145',hashlib.sha256(dsp).hexdigest())
a,b=platform.split(mark);c,d=platform.split(base)
assert a==c and [z for z in b if z[0]!=b'ANIZ']==[z for z in d if z[0]!=b'ANIZ']
assert len([1 for t,v in b if t==b'ANIZ'])==1
X=dict(b)[b'ANIZ'];Y=dict(d)[b'ANIZ']
assert X[:183]==Y[:183] and X[8:183]==bytes(i%N for i in range(175))
frames=bootanim.decode(X)
prev=bootanim.decode(Y)
diff=lambda x,y:bytes(p^q for p,q in zip(x,y,strict=True))
delta=diff(frames[0],prev[0])
assert any(delta) and all(diff(x,y)==delta for x,y in zip(frames,prev,strict=True))
assert len(frames)==N and all(ink(j)==ink(j+N) and version<=ink(j) and wordframe(j,bootscreen)==frames[j] for j in range(N))
print('Boot caption only, identical executable chunks and unchanged ring. Timing, 58 frames and 3 rotations PASS')
print('Input',hashlib.sha256(syx.read_bytes()).hexdigest())
