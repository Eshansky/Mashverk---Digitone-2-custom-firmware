from live105 import *
from dnfw.firmware.load import load
import live105
FR136=0x80005e60;SH=0x4689f000
pat=0x4121898c
k136=0x4210c08c
def setup136():
 initialize()
 live105.kit=k136
 put(0x800052a0,k136)
 put(0x42c5a9a0,pat)
 put(SH,1,0)
 put(SH+40,pat,k136,2,0,2)
 put(0x80005218,0,0)
 for t in range(16):
  put(0x800052a8+4*t,snd(0))
  half(k136+20+2*t,100<<8)
  u.mem_write(snd(t)+222,bytes([19 if t==1 else 18,0,3]))
  for k,n in [(32,0),(43,64),(67,127),(69,64),(77,127),(81,8),(82,127),(83,32),(84,95),(89,64),(90,110),(91,1)]:
   half(snd(t)+20+2*k,n<<8)
def pack136(t=0,busy=0):
 put(SH,rd(SH)+1,busy)
 half(FR136+44,0)
 for j in (34,36,38,40):half(FR136+j,0)
 for i in range(16):
  half(FR136+148+i*2,18 if i==0 else 4);half(FR136+2650+i*2,0)
 call(env['env_tick'])
 return [r16(FR136+148+i*2)for i in range(16)]
if __name__=='__main__':
 setup136();print((y/'stage/SHA256SUMS').read_text())
 print('selected',hex(snd(1)),ext(snd(1),6))
 print('first',pack136(),hex(r16(FR136+34)),hex(r16(FR136+44)))
 print('second',pack136(),hex(r16(FR136+34)),hex(r16(FR136+44)))
 print('busy',pack136(busy=0xffff),hex(r16(FR136+34)),hex(r16(FR136+44)))
 val(0,104,90);val(0,107,2);val(0,108,0);val(0,101,0);val(0,103,63)
 half(SH+10,8192)
 half(FR136+168+180,0x6000)
 print('follower',pack136(),r16(FR136+168+180),row(snd(0))[:8])
