from live105 import *
initialize()
sh=0x80005e60
for t in range(16):
 call(env['select97'],snd(t),0,8)
 val(t,127,50+t);half(addr(t,65),(32 if t<8 else 96)<<8)
 lfo(t,t%3,65,80 if t%2==0 else 64)
evaluate()
levels=[r16(addr(t,65)) for t in range(16)]
print('signed LFO',[(i^32768)-32768 for i in levels])
assert all(z==(((32 if t<8 else 96)*256+(2047 if t%2==0 else 0))&65535)for t,z in enumerate(levels)),levels
assert call(0x400dc30e,410)==0x1e00
def tag(i):return 0x80 if i==4 else 0x4000|((i>>1)<<9)|((i&1)<<7)
def frame(j):
 for t,z in enumerate(levels):half(sh+298+146*t,z)
 w=transmit();flags=(j&1)<<8;half(sh+2570,flags);call(env['transport77'])
 word=r16(sh+2570)
 assert word&256==flags and all(a!=0 for a in w)
 return word&0xfeff
for values in (levels,[256]*16,[127*256]*16,[64*256]*16):
 levels=values
 expected={tag(i)|(((z>>8)-64)&127) for i,z in enumerate(levels)}
 rec={q for j in range(44) if (q:=frame(j)) in expected}
 assert rec==expected,(rec,expected-rec)
val(0,101,0);val(0,102,0);val(0,103,63);val(0,104,65);val(0,108,0)
events=[]
for j in range(80):
 half(sh+34,int(j==0))
 q=frame(j)
 if q&0xfe80==tag(0):events.append(((q&127)^64)-64)
print('MOD',events)
assert events and min(events)==-63
print('PASS 16 tracks signed spread, LFO1/2/3, MOD, neutral, COMP and transport')
