from live105 import *
initialize()
sh=0x80005e60
for t in range(16):
 call(env['select97'],snd(t),0,8)
 val(t,127,50+t)
 half(addr(t,65),64<<8)
 lfo(t,t%3,65,80 if t%2==0 else 64)
evaluate()
print('buf', [r16(addr(t,65))for t in range(16)],'lane',[packet(t) for t in range(16)])
print('out', [hex(x) for x in transmit()])
print('mask',hex(call(0x400dc30e,410)))
assert call(0x400dc30e,410)==0x1e00
levels=[r16(addr(t,65))for t in range(16)]
assert all(z==(18431 if i%2==0 else 16384)for i,z in enumerate(levels))
def tag(i):return 0x80 if i==4 else 0x4000|((i>>1)<<9)|((i&1)<<7)
def frame(j):
 for t,z in enumerate(levels):half(sh+298+146*t,z)
 w=transmit()
 flags=(j&1)<<8
 half(sh+2570,flags)
 call(env['transport77'])
 word=r16(sh+2570)
 assert word&256==flags
 return word&0xfeff,w
expected={tag(i)|(z>>8)for i,z in enumerate(levels)}
rec=set()
for j in range(40):
 q,w=frame(j)
 if q in expected:rec.add(q)
 assert all(a!=0 for a in w)
assert rec==expected,(rec,expected-rec)
print('PASS spread LFO1-3, native mask and COMP packets across all 16 lanes')
val(0,101,0);val(0,102,0);val(0,103,63);val(0,104,65);val(0,108,100)
events=[]
for j in range(80):
 half(sh+34,int(j==0))
 q,w=frame(j)
 if q&0xfe80==tag(0):events.append(q&127)
print('MOD output',events)
assert events and max(events)>levels[0]>>8
print('PASS mod envelope to spread')
