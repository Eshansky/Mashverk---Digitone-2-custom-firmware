from lab97 import *
import struct
def display(a):
 if a<0x40000000 or a>=0x469fffff:return a
 return bytes(u.mem_read(a,37)).split(bytes(1))[0]
for i in [45,46,47,48,50,98,103,207]+list(range(321,331)):
 a=0x468fffcc+i*60
 v=struct.unpack('>15I',bytes(u.mem_read(a-8,60)))
 print(i,*v[:12],*[display(x) for x in v[12:]])
