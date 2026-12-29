import math,json,struct,zlib,base64
from pathlib import Path
root=Path(__file__).parent
def dot(x,y):
 assert -10<=x<=10 and 0<=y<=16,(k,v,x,y)
 pixels.add((x,y))
def line(*pts):
 for (x,y),(a,b) in zip(pts,pts[1:]):
  n=max(abs(a-x),abs(b-y),1)
  for i in range(n+1):dot(round(x+(a-x)*i/n),round(y+(b-y)*i/n))
def mirror(*pts):
 for s in (-1,1):line(*[(x*s,y) for x,y in pts])
def eye(y,m):
 if m<.08:mirror((1,y),(3,y))
 elif m>.85:mirror((2,y),(3,y-1),(4,y))
 else:mirror((3,y-1),(3,y))
def mouth(y,n):
 if n==0:line((-1,y),(1,y))
 elif n==1:mirror((0,y),(1,y),(2,y-1))
 elif n==2:mirror((0,y-1),(1,y-1),(1,y),(0,y))
 else:mirror((0,y-2),(2,y-2),(1,y),(0,y))
def body(k,m):
 h=round(4*m);w=6+round(m*2);t=6-h
 # common feet, cheeks
 mirror((0,14),(w-2,14),(w,12),(w,t+2))
 mirror((w-3,15),(w-3,16),(w-1,16))
 if k==0:
  mirror((w,t+2),(w-3,t),(0,t))
  if m>.65:mirror((w-2,t-2),(w-1,t-2))
  if m>.93:line((0,0),(0,0))
 if k==1:
  mirror((w,t+2),(w-1,t-2),(w-4,t+1),(0,t+1))
  if m>.35:mirror((w+1,10),(w+2,9))
  if m>.7:mirror((w+1,12),(w+2,13))
 if k==2:
  mirror((w,t+2),(w,t+1),(w-1,t),(0,t))
  line((0,t),(0,t-2),(-1,t-2),(1,t-2))
  mirror((w+2,8),(w+2,10))
  if m>.6:mirror((w+1,7),(w+2,7))
 if k==3:
  mirror((w,t+2),(w-2,t),(w-3,t+1),(0,t+1))
  mirror((w-2,t),(w-1,t-2))
  mirror((w,9),(10,7-h//2),(10,11),(w+1,10),(w,12))
 eye(10-round(3*m),m)
 if m>.06:mouth(12,min(3,int(m*4)))
def jelly(m):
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
def sub(m):
 y=8-round(4*m)
 line((-8,y+1),(-7,y),(4,y),(7,y+3),(4,y+6),(-6,y+6),(-8,y+4),(-8,y+1))
 line((-8,y+2),(-10,y+1),(-10,y+5),(-8,y+4))
 line((-3,y),(-3,y-2),(1,y-2),(1,y),(0,y))
 line((-1,y-2),(-1,y-4),(1,y-4))
 for i in range(1+round(m*2)):
  x=-5+i*4;line((x,y+3),(x+1,y+3))
 for x,a in [(8,0),(10,2),(7,4),(9,6)]:
  if a<=round(6*m):dot(x+int(a==4),9-a)
 for x in (-9,-4,1,6):line((x,16),(x+1,15),(x+2,16),(x+3,16))
def ghost(m):
 g=round(3*m);x=g
 def L(*pts):line(*[(a+x,b) for a,b in pts])
 L((-5,14),(-5,7),(-4,5),(-2,3),(2,3),(5,6),(5,14),(3,12),(1,14),(-1,12),(-3,14),(-5,14))
 for a in [-1,3]:L((a,6),(a,8))
 for j in range(round(4*m)):
  a=x-7-2*j
  line((a,7+j%2),(a,12-j%2))
 if m>.45:line((9,6),(10,7),(10,10),(9,11))
 if m>.8:L((0,10),(2,10))
def twins(m):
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
def soft(m):
 # spikes round out into a soft loaf
 d=round(5*(1-m));y=4+round(m*2)
 pts=[(-9,11),(-8,7)]
 for i in range(-6,7,3):
  pts += [(i-1,y+1),(i,max(0,y-d)),(i+1,y+1)] if d else [(i,5)]
 pts += [(8,7),(9,11),(7,14),(-7,14),(-9,11)]
 line(*pts);eye(9,m*.8+.1);mouth(12,1 if m>.5 else 0)
 mirror((4,15),(6,15))
def dog(m):
 # floppy ear, nose, jaw, bark
 line((-9,9),(-9,5),(-6,2),(-2,2),(1,5),(1,6),(5,6),(5,9),(-1,9))
 line((-6,3),(-7,9),(-5,11),(-3,9),(-3,5))
 line((-6,11),(-6,15),(-1,15),(0,13))
 line((4,7),(5,7));line((-1,5),(-1,6))
 y=10+round(4*m)
 line((-1,9),(0,y),(3,y),(2,y+1),(-1,y+1))
 for j in range(round(m*3)):
  a=6+j
  if j==0:line((7,8),(9,8))
  elif j==1:line((a,5),(a+2,3))
  else:line((a-1,11),(a+1,13))
def sprite(idx,value):
 global pixels,k,v
 k=idx;v=value;pixels=set();m=value/(120 if k==7 else 127)
 if k<4:body(k,m)
 else:[jelly,sub,ghost,twins,soft,dog][k-4](m)
 return sorted(10+x+y*21 for x,y in pixels)
data=json.loads((root/'base.json').read_text())
for idx,row in enumerate(data):
 row['new']=[sprite(idx,i) for i in range(len(row['old']))]
 print(row['name'],len(set(map(tuple,row['new']))))
font=json.loads((root/'font.json').read_text())
def chunk(n,s):return struct.pack('>I',len(s))+n+s+struct.pack('>I',zlib.crc32(n+s))
def write(file,w,h,s):
 buf=bytearray([15])*w*h
 for x,y in ink:
  assert 0<=x<w and 0<=y<h,(x,y)
  buf[y*w+x]=245
 raw=b''.join((b'\0'+b''.join(bytes([b])*s for b in buf[j*w:(j+1)*w]))*s for j in range(h))
 (root/file).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w*s,h*s,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b''))
def txt(label,x,y):
 for i,ch in enumerate(label):
  if ch==' ':continue
  for a,b in font[ch]:ink.add((x+i*6+a,y+b))
def draw(frame,x,y):
 for a in frame:ink.add((x+a%21,y+a//21))
def strip(ids,filename):
 global ink
 ink=set()
 for j,i in enumerate(ids):
  row=data[i];y=6+j*25
  txt(row['name'].replace(' PHASE',''),6,y+11)
  txt(params[i],48,y+11)
  for q,m in enumerate([0,.24,.5,.75,1]):
   draw(row['new'][round(m*(len(row['old'])-1))],79+30*q,y)
 write(filename,226,25*len(ids)+4,5)
params=['BODY']*4+['AMT','SUB','VIB','DET','SFT','BARK']
strip(range(4),'Body.png')
strip(range(4,10),'Synths.png')
ink=set()
for j,row in enumerate(data):
 x=136*(j%2);y=60*(j//2)
 for a in row['base']:ink.add((x+a%128,y+a//128))
 draw(row['new'][90],x+row['x']-10,y+row['y']-8)
write('Screens.png',272,300,4)
html=(root/'template.html').read_text().replace('DATASET',json.dumps(data,separators=(',',':'))).replace('FONTSET',json.dumps(font))
(root/'PixelLab.html').write_text(html)
