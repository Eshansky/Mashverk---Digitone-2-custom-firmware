from frames136 import *
from unicorn import UC_HOOK_CODE
import sys
CTRL=0x4689f200
evt=0x41300000
lst=evt+256
def arm(t,mask):
 put(SH,rd(SH)+1,65535)
 put(SH+40,pat,k136,mask&~t,mask&t,mask)
def hit(t,flags=0x681,locks=(),length=0,note=60,full=False):
 u.mem_write(evt,bytes(128))
 put(evt+4,1);put(evt+16,t,1)
 put(evt+32,0xffffffff)
 u.mem_write(evt+36,bytes([t,0,note,100,length,0]))
 put(evt+44,snd(t));put(evt+56,flags);put(evt+84,lst if locks else 0)
 put(lst+8,len(locks))
 for k,(s,v) in enumerate(locks):half(lst+20+8*k,s);half(lst+22+8*k,v)
 if full:
  u.reg_write(UC_M68K_REG_A0,evt);u.reg_write(UC_M68K_REG_A7,sp)
  u.emu_start(0x40026566,0x40026e50,count=50000)
  assert u.reg_read(UC_M68K_REG_PC)==0x40026e50 and u.reg_read(UC_M68K_REG_A7)==sp
  return 1
 return call(env['classify145'],evt)
def tick(m=4):
 put(SH,rd(SH)+1);call(env['env_tick'])
 return [[rd(CTRL+8+96*j+4*k)for k in range(24)]for j in range(m)]
def prep(mask=30):
 setup136()
 arm(0,0);call(env["env_tick"])
 for t in range(16):
  if not 1<<t&mask:u.mem_write(snd(t)+222,bytes([18,0]));continue
  u.mem_write(snd(t)+222,bytes([19,0]))
  for k,v in [(65,64),(81,0),(82,127),(85,0),(84,127),(67,62),(69,127),(71,0),(72,127),(73,100)]:half(snd(t)+20+k*2,v<<8)
 arm(mask,mask)
if __name__=='__main__':
 print((y/'stage/SHA256SUMS').read_text())
 prep()
 assert hit(0)==0
 owners=bytes(u.mem_read(0x80005220,0x130))
 print('init',tick()[0])
 for t in range(1,5):hit(t,locks=[(90,20*t<<8),(67,(12*t)<<8),(69,64<<8)],full=True)
 a=tick();print('hit',a)
 assert [p[4]for p in a]==[2000,4000,6000,8000] and [p[7]for p in a]==[12,24,36,48]
 hit(2,0x7801,[(90,37<<8)],full=True)
 a=tick();assert [p[4]for p in a]==[2000,3700,6000,8000]
 for j in range(26):a=tick()
 print('off',a[0]);assert all(not p[4] for p in a)
 assert owners==bytes(u.mem_read(0x80005220,0x130))
 arm(0,30);a=tick();assert all(p[4]==11000 for p in a)
 print('4 BUS, zero allocator writes, IRQ dispatch, gate, lock-only, expiry, return PASS')
 for t in range(1,5):
  u.mem_write(snd(t)+22,struct.pack('>8H',112<<8,1<<8,64<<8,67<<8,1<<8,0,0,96<<8))
 a=np.array([tick()[0][7] for _ in range(200)]) if False else [tick()[0][7] for _ in range(200)]
 print('LFO',min(a),max(a));assert max(a)>min(a)
