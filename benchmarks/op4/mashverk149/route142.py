from live105 import *
print((y/'stage/SHA256SUMS').read_text())
initialize()
sh=0x80005e60
targets=[32,35,36,38,40,41,42,43]
for t in range(16):
 k=targets[(t//2)%8]
 u.mem_write(snd(t)+222,bytes([20+((t//2)%2)]))
 call(env['select97'],snd(t),0,8)
 val(t,127,50+t)
 for a in targets:half(addr(t,a),64<<8)
 lfo(t,(t//6+t//2)%3,k,80 if t%2==0 else 64)
evaluate()
for t in range(16):
 k=targets[(t//2)%8]
 vals=[r16(addr(t,a))for a in targets]
 print('lfos',t,k,vals)
 for a,v in zip(targets,vals):
  assert (v>16384 if a==k and t%2==0 else v==16384),(t,k,a,v)
print('PASS LFO1-3 to eight synth slots on isolated tracks')
for t in range(16):
 for j in range(3):lfo(t,j,0,64)
 k=targets[t//2]
 for z,v in [(101,0),(102,0),(103,63),(104,k),(108,100 if t%2==0 else 64)]:val(t,z,v)
 assert call(env['lfo4_on_get'],snd(t),104)&65535==k<<8
def loc(t,k):return sh+168+t*146+2*k
seen=set()
for j in range(30):
 half(sh+34,65535 if not j else 0)
 for t in range(16):
  for k in targets:half(loc(t,k),64<<8)
 w=transmit()
 for t in range(16):
  for k in targets:
   f=r16(loc(t,k))
   if f!=64<<8:
    assert t%2==0 and k==targets[t//2] and f>64<<8,(t,k,f)
    seen.add((t,k))
print('env',seen)
assert seen=={(i,targets[i//2]) for i in range(0,16,2)}
print('PASS Mod Envelope, carriers isolated and packet destinations')
