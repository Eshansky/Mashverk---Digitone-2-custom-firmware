from live105 import *
calls=[0]
def step(uc,pc,sz,d):calls[0]+=1
h=u.hook_add(UC_HOOK_CODE,step)
u.ctl_flush_tb()
initialize()
def choose(i,m):call(env['select97'],snd(i),0,m)
def allfx(m):
 for t in range(16):choose(t,m)
def snds():return [row(snd(t)) for t in range(16)]
def target(i,j,dst):u.mem_write(snd(i)+28+j*16,bytes([dst,0]))
def dry():
 u.mem_write(0x80005e60,bytes(2688))
 half(0x80005e60+34,65535)
 for t in range(16):half(0x80005e60+168+146*t+180,0x4000)
def count(name):
 dry(); transmit();dry()
 calls[0]=0;call(env['env_tick']);assert calls[0]>100
 vals=[packet(t) for t in range(16)]
 print(name,'CF instructions (not cycles), 16 tracks',calls[0],'tagged words',sum(bool(v) for v in vals))
 return vals,calls[0]
assert all(v[13]==0x2000 for v in snds())
a,blank=count('fresh defaults')
assert not any(a)
for m in (0,1,2,3,4):
 allfx(m);w,_=count(['PG DEP 0','SHIFT','TAPE','REVERSE','BYPASS'][m])
 if m in (0,4):assert not any(w)
 else:assert all(w)
for t in range(16):
 choose(t,t%4)
 k=[116,117,123,120][t%4]
 target(t,0,k);target(t,1,35);target(t,2,k)
 val(t,104,k)
 choose(t,4)
 assert row(snd(t))[3]==0
 assert [r16(snd(t)+28+j*16) for j in range(3)]==[0,35<<8,0]
for n in range(12):
 dry()
 for t in range(16):
  for j in range(3):
   call(env['collect105'],t,j,109+(t+n+j)%19,110<<8)
 assert not any(transmit())
 assert all(r16(0x80005e60+168+146*t+180)==0x4000 for t in range(16))
assert all(v[13]==0x2000 for v in snds())
print('BYPASS deletes prior FX routes, keeps unrelated LFO routing, ignores stray FX values on all tracks without gating volume PASS')
