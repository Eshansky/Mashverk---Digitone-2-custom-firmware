"""One 7-bit scale shared by the ColdFire UI and SHARC."""
import struct
BASE=0x2e4000
anchors=[0,1,2,3,5,7.5,10,15,20,30,45,65,90,140,220,340,500]
def time(x):
 i=min(15,x//8)
 return anchors[i]+(anchors[i+1]-anchors[i])*(x-i*8)/(7 if i==15 else 8)
ms=[time(x) for x in range(128)]
ct=[round(100*120**(x/127)) for x in range(128)]
def inv(t):return 1/(48*t) if t else 1
rows=[[48*t for t in ms],[inv(t) for t in ms],[inv(t/5) for t in ms],[inv(t*2) for t in ms],[v/48000 for v in ct]]
bank=b''.join(struct.pack('<128f',*row) for row in rows)
def header():
 return ''.join('static const unsigned short '+name+'[]={'+','.join(map(str,row))+'};\n' for name,row in [('ktime',[round(t*10) for t in ms]),('kfreq',ct)])
