from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=6
init(t)
def expected(delay,attack,decay,end):
 a=22+(delay*14+63)//127
 b=a+3+(attack*25+63)//127
 d=b+3+(decay*49+63)//127
 e=8+(end*15+63)//127
 p={(b,y) for y in range(8,24,3)}|{(d,y) for y in range(8,e,3)}
 if delay:p.update((a,y) for y in range(8,24,3))
 knots=[(21,8),(a,8),(b,23),(d,e),(123,e)]
 for (x,y),(xx,yy) in zip(knots,knots[1:]):
  steps=max(abs(xx-x),abs(yy-y))
  for i in range(steps+1):p.add((x+int((xx-x)*i/steps),y+int((yy-y)*i/steps)))
 for x,y in knots[1 if delay else 2:4]:
  p.update((x+i,y+j) for i in (-1,0,1) for j in (-1,0,1) if i or j)
 return p
frames=[];count=0
for page in range(1,5):
 for z in [(0,0,0,0),(127,127,127,127),(0,0,127,0),(127,127,0,0),*[(q,127-q,q,(q*31)%128) for q in range(128)],[(0,12,100,0),(74,77,85,32),(25,122,53,70),(105,30,112,11)][page-1]]:
  for i,value in enumerate(z):
   j=8*page+4+i;words[oid[j]]=raw(j,value)
  p=render()
  actual={(x,y) for x,y in p if 7<=y<=24}
  assert expected(*z)==actual,(page,z,sorted(expected(*z)^actual)[:10])
  count+=1
 frames.append(p)
 print('page',page,count,flush=True)
png('op4-envelope',frames,2,5)
print('Straight ADE PASS',count)
