"""Mashverk. Tiny custom 7-pixel title under the three rotating rings."""
from math import pi,sin,cos,atan2,hypot
from functools import lru_cache
N=58
font={
 'M':(5,[17,27,21,17,17,17,17]),
 'a':(4,[0,0,14,1,7,9,7]),
 's':(4,[0,0,7,8,6,1,14]),
 'h':(4,[8,8,14,9,9,9,9]),
 'v':(5,[0,0,17,17,17,10,4]),
 'e':(4,[0,0,6,9,15,8,7]),
 'r':(3,[0,0,5,6,4,4,4]),
 'k':(4,[8,8,9,10,12,10,9]),
 '3':(3,[0,0,7,1,7,1,7]),'2':(3,[0,0,7,1,7,4,7]),'1':(3,[0,0,2,6,2,2,7]),'0':(3,[0,0,7,5,5,5,7]),'.':(1,[0,0,0,0,0,0,1]),' ':(3,[])}
def text(s,y):
 x=64-sum(font[c][0]+1 for c in s)//2
 pts=set()
 for c in s:
  w,rows=font[c]
  pts.update((x+i,y+j)for j,row in enumerate(rows)for i in range(w)if row&(1<<(w-1-i)))
  x+=w+1
 return pts
version=text('Mashverk 1.0.3',53)
@lru_cache(None)
def ink(f):
 t=(f%N)*2*pi/N
 img=version.copy()
 for i,r in enumerate((20.5,16.5,12.5)):
  a=t-pi/2-i*pi*.21
  b=a-1.08
  for x in range(-22,23):
   for y in range(-22,23):
    if abs(hypot(x,y)-r)>=1.02:continue
    if (a-atan2(y,x))%(2*pi)>=1.08 or min(hypot(x-r*cos(p),y-r*sin(p)) for p in (a,b))<1.05:img.add((63+x,26+y))
 return img
