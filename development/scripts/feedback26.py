from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=6
init(t)
page=0
desc=call(0x400c24ee,6,page)
assert [rd(desc+8+4*i) for i in range(8)]==[oid[i] for i in [0,2,1,4,3,5,6,7]]
sample=[];details=[]
for alg in range(12):
 words[oid[0]]=raw(0,alg)
 for fbo in range(4):
  words[oid[2]]=raw(2,fbo)
  frames=[]
  for fbk in (0,1,63,127):
   words[oid[1]]=raw(1,fbk)
   frames.append(render())
  assert frames[1]==frames[2]==frames[3]
  x=111-26*fbo
  assert frames[0]^frames[1]=={(x+dx,y) for dx in range(-4,5) for y in range(39,46)}
  for i in range(4):
   sx=116-26*i
   marker={(sx+k,48) for k in range(5)}|{(sx+4,44+k) for k in range(5)}
   assert (marker<=frames[0])==(i==fbo)
  if alg==0:sample.extend(frames[:2])
  if alg in [3,5,7,10] and fbo==3:details.append(frames[1])
png('feedback',sample,2,3)
png('global',sample[2:4],2,4)
png('routing',details,2,3)
print('12 algorithms x 4 FBO x 4 FBK: badge, fill and parameter bindings OK')
