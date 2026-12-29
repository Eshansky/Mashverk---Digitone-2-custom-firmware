"""128x64 panel framebuffer generator. Coordinates use top left origin."""
from pathlib import Path
import json,math,struct,zlib
from math import sin,cos,pi
q=Path(__file__).resolve().parent
font=json.loads((q/'../../../development/src/dnfw/font3x5.json').read_text())['glyphs']
font.update({k:[f'{a:03b}' for a in v] for k,v in {'D':[6,5,5,5,6],'G':[7,4,5,5,7],'I':[7,2,2,2,7],'T':[7,2,2,2,2],'O':[7,5,5,5,7],'N':[5,7,7,7,5],'E':[7,4,6,4,7],'W':[5,5,7,7,5],'H':[5,5,7,5,5],'4':[5,5,7,1,1],'6':[7,4,7,5,7]}.items()})
def pixel(x,y,c=1):
 x=round(x);y=round(y)
 if 0<=x<128 and 0<=y<64:(lit.add if c else lit.discard)((x,y))
def box(x,y,w,h,c=1):
 for i in range(w):
  for j in range(h):pixel(x+i,y+j,c)
def path(*a,c=1):
 for (x,y),(u,v) in zip(a,a[1:]):
  n=max(abs(x-u),abs(y-v),1)
  for j in range(n+1):pixel(x+(u-x)*j/n,y+(v-y)*j/n,c)
def tiny(x,y,s,step=4):
 for ch in s:
  for j,row in enumerate(font.get(ch,font[' '])):
   for i,v in enumerate(row):
    if v=='1':pixel(x+i,y+j)
  x+=step
def spark(x,y,z=1):
 box(x-z,y,2*z+1,1);box(x,y-z,1,2*z+1)
def disc(x,y,r,c=1):
 for j in range(-r,r+1):
  for i in range(-r,r+1):
   if i*i+j*j<=r*r+r//2:pixel(x+i,y+j,c)
def word(s,y,sx=3,sy=2,shift=0,left=None):
 letters={'O':[14,27,27,27,27,27,14],'R':[62,51,51,62,60,54,51],'B':[62,51,51,62,51,51,62],'I':[3]*7,'T':[63,63,12,12,12,12,12],'P':[30,27,27,27,30,24,24],'L':[24,24,24,24,24,24,31],'A':[14,27,27,31,27,27,27],'M':[99,119,127,107,99,99,99]}
 w=[max(letters[ch]).bit_length() for ch in s]
 x=(128-(sum(w)+len(w)-1)*sx)//2 if left is None else left
 for ch,n in zip(s,w):
  for j,row in enumerate(letters[ch]):
   for i in range(n):
    if row&(1<<(n-1-i)):
     for l in range(sy):box(x+i*sx+(7*sy-1-j*sy-l)*shift//sy,y+j*sy+l,sx,1)
  x+=(n+1)*sx
def footer():
 tiny(8,55,'DIGITONE II');tiny(91,55,'HW 146',5)
def imp(f):
 # Imp hanging from a mixer rail, forked tail. It peeks, blinks, then flicks the tail.
 rise=[25,21,16,10,5,2,0,-1,0][min(f,8)]
 y=8+rise
 def pt(*pts):path(*[(x,y+z)for x,z in pts])
 for sx in (1,-1):
  def h(x):return 31+sx*x
  pt((h(2),9),(h(6),10),(h(10),8),(h(13),4),(h(14),0),(h(16),4),(h(16),10),(h(14),15),(h(16),18),(h(16),25),(h(13),29),(h(9),31),(h(9),36))
  for i in range(4):box(h(13+i),y+8-i,1,5-i)
  pt((h(15),18),(h(21),15),(h(19),20),(h(16),22))
  if f in (11,12,26):box(min(h(4),h(10)),y+20,7,1)
  else:
   for i in range(8):
    a=19-i//3;box(h(i+3),y+a,1,4+(i//3)-(i==0)-(i==7))
   box(min(h(5),h(6)),y+19,2,3,0)
  pt((h(8),25),(h(5),27),(31,27))
  pixel(h(5),y+28)
 box(29,y+9,5,1)
 pt((31,9),(29,6),(33,7),(35,5))
 t=round(2*math.sin(f*.45))
 path((41,41),(51,38),(56,33),(56,28),(55,25+t),(55,21+t))
 path((52,23+t),(55,17+t),(60,22+t),(55,21+t),(52,23+t))
 box(0,42,62,21,0)
 box(6,42,116,1)
 for a in (16,38):
  for j in range(3):
   x=a+j*3
   box(x,39,4,7,0)
   path((x,43),(x,40),(x+1,39),(x+2,40),(x+2,43),(x+1,44),(x,43))
 word('IMP',16,3,3,1,66)
 for x,z in [(7,12),(54,7),(61,30),(113,9)]:
  if f>6:spark(x,z,2 if (f+x)%17<4 else 1)
 footer()
def orbit(f):
 cx=63;cy=17;r=12
 disc(cx,cy,r);disc(cx+4,cy-3,10,0)
 for j in range(-8,7,3):
  for i in range(-4,10):
   if i*i+j*j<99 and (j>0 or i<1):pixel(cx+i,cy+j-i//3)
 def pos(a):return cx+round(30*cos(a)),cy+round(6*sin(a)-8*cos(a))
 for j in range(330):
  a=2*pi*j/330
  u,v=pos(a)
  if sin(a)<0 and (u-cx)**2+(v-cy)**2<196:continue
  if sin(a)>0:pixel(u,v-1,0);pixel(u,v+1,0)
  pixel(u,v)
 u,v=pos(2*pi*f/32+0.35)
 disc(u,v,3,0);disc(u,v,2)
 for x,z in [(13,20),(26,8),(43,11),(92,25),(106,15),(118,6)]:
  spark(x,z,2 if (x+f)%17<3 else 1 if (x+f)%17<9 else 0)
 word('ORBIT',35,4,2)
 tiny(28,55,'DIGITONE II  HW146')
def polar(f):
 z=22-12*min(f,18)//18
 disc(77,z+4,10)
 for j in range(128):
  k=round(21-4*sin(.13*j)-2*sin(.21*j)-4*sin(.076*j))
  k=min(k,10+abs(55-j)*3//4,14+abs(87-j)*2//3)
  box(j,k,1,40,0)
  if 3<j<124:
   pixel(j,k+1)
   for l in range(2,6):
    if j>4 and sin(j*.13)+sin(j*.32)>l*.28:pixel(j-l+1,k+l)
 for j in range(9,120,6):
  l=round((3*sin(j*213)+3*sin(j*85)))
  pixel(j,8+l)
 for x,k in [(17,6),(41,13),(99,9),(112,15)]:spark(x,k,1+int((f+x)%22<3))
 word('POLAR',33,4,2)
 tiny(28,55,'DIGITONE II  HW146')
def frame(n,f):
 global lit
 lit=set();[imp,orbit,polar][n](f)
 return lit
def dump(path,images,scale=5):
 def chunk(k,d):return struct.pack('>I',len(d))+k+d+struct.pack('>I',zlib.crc32(k+d))
 rows=[]
 for i,im in enumerate(images):
  if i:rows.extend([bytes([0])+bytes([158])*128*scale]*2)
  rows.extend((bytes(1)+b''.join(bytes([247 if (x,y) in im else 9])*scale for x in range(128))) for y in range(64) for _ in range(scale))
 path.write_bytes(bytes.fromhex('89504e470d0a1a0a')+chunk(b'IHDR',struct.pack('>IIBBBBB',128*scale,len(rows),8,0,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows)))+chunk(b'IEND',b''))
if __name__=='__main__':dump(q/'names146.png',[frame(n,20) for n in range(3)],4)
