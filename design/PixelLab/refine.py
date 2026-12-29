from pathlib import Path
p=Path(__file__).with_name('art.py')
s=p.read_text()
a=s.index('def jelly');b=s.index('def sub')
s=s[:a]+'''def jelly(m):
 y=4-round(3*m)
 mirror((0,y),(3,y),(6,y+3),(6,9),(0,9))
 eye(y+3,min(.78,m))
 if m>.5:line((-1,7),(1,7))
 d=round(m*4)
 mirror((5,10),(5+d,12),(5+d,14),(6+d,15))
 u=round(2*m)
 mirror((2,10),(2+u,12),(2,15))
 if m>.65:mirror((8,5),(9,4))
 if m>.93:mirror((8,2),(8,1))
''' + s[b:]
s=s.replace('y=9-round(5*m)','y=8-round(4*m)').replace('(-1,y-4),(1,y-4)','(-1,y-4),(1,y-4)').replace('if a<=round(6*m):dot(x,9-a)','if a<=round(6*m):dot(x+int(a==4),9-a)').replace('for x in (-9,-4,1,6):line((x,15),(x+1,14),(x+2,15),(x+3,15))','for x in (-9,-4,1,6):line((x,16),(x+1,15),(x+2,16),(x+3,16))')
a=s.index('def twins');b=s.index('def soft')
s=s[:a]+'''def twins(m):
 # Front face masks the rear outline. The side of the echo indicates polarity.
 d=round(10*abs(m*2-1));s=1 if m>=.5 else -1
 for front in [False,True]:
  a=(d//2 if not front else d//2-d)*s
  y=8+round(d*.25)*(1 if not front else -1)
  if front:pixels.difference_update([(i,j) for i,j in pixels if abs(i-a)<=4 and abs(j-y)<=4 and abs(i-a)+abs(j-y)<=6])
  line((a-4,y-2),(a-2,y-4),(a+2,y-4),(a+4,y-2),(a+4,y+2),(a+2,y+4),(a-2,y+4),(a-4,y+2),(a-4,y-2))
  for i in (-2,2):line((a+i,y-1),(a+i,y))
  line((a-1,y+2),(a+1,y+2))
 if m==.5:mirror((6,7),(7,8),(9,5))
 elif d<5:line((s*7,6),(s*9,8),(s*7,10))
''' +s[b:]
s=s.replace("txt(['BODY']*4 and params[i]","txt(params[i]").replace("row['name'].replace(' PHASE','')","row['name'].replace(' PHASE','')")
p.write_text(s)
