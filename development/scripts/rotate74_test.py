"""Use the on-device button handler. Compare against Python lists on every turn."""
from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('seen.clear()')])
print(hashlib.sha256(Path('../builds/OP4-HW74-candidate.syx').read_bytes()).hexdigest())
import random
rng=random.Random(741)
def row(addr=snd):return [call(env['ext_get'],addr,j)&65535 for j in range(20)]
def steps(r):return [(r[16+i//4]>>(4*(i%4)))&15 for i in range(16)]
def store(seq):
 for j in range(4):
  call(env['ext_set'],snd,16+j,sum(seq[4*j+b]<<(4*b) for b in range(4)))
 assert steps(row())==seq
def rotate(seq,n,k):
 return ((seq[1:n]+seq[:1]) if k==left else (seq[n-1:n]+seq[:n-1]))+seq[n:]
def snapshot():
 data=0x80031111
 copy=0x80036001
 assert call(0x400dd6a6,data,snd,0)&255
 assert call(0x400dd1ea,copy,data)&255
 assert row(copy)==row()
def chord(k,repeat=0):
 assert key(k,3)==1
 for z in range(repeat):assert key(k,11)==1
 assert key(k,18)==1
 assert call(rd(vt+136),view)==38
def intercept(uc,pc,length,data):
 raise AssertionError('stock arrow handler unexpectedly received FUNC combination')
u.hook_add(UC_HOOK_CODE,intercept,begin=0x4006787c,end=0x4006787c)
press(yes)
count=0
for n in range(1,17):
 setval(334,n)
 for k in (left,right):
  seed=list(range(16));rng.shuffle(seed)
  store(seed)
  frozen=row()
  seq=seed
  for i in range(n):
   old=cursor()
   chord(k)
   seq=rotate(seq,n,k)
   state=row()
   assert cursor()==old and state[:16]==frozen[:16]
   assert steps(state)==seq and seq[n:]==seed[n:],(n,i,k,seq,steps(state))
   assert get(338)==(seq[old]&7)+1
   press(right)
   count+=1
  assert row()==frozen
  chord(k)
  assert steps(row())==rotate(seed,n,k)
  snapshot()
  chord(left if k==right else right)
  assert row()==frozen
  chord(k,2)
  assert steps(row())==rotate(rotate(rotate(seed,n,k),n,k),n,k)
print(count,'rotations, both directions, muted levels, unchanged tail, fixed cursor PASS')
print('32 rotated sound roundtrips and auto-repeat PASS')
setval(334,13)
setval(340,91)
store([15,1,2,9,10,14,7,5,11,12,3,14,8,7,9,1])
before=row()
frames=[pixels(handler())]
chord(right)
frames.append(pixels(handler()))
chord(left)
frames.append(pixels(handler()))
assert frames[0]!=frames[1] and frames[2]==frames[0] and row()==before
png('pulse-rotate',frames,1,5)
press(no)
print('Rendered pattern before/right/left matches PASS')
