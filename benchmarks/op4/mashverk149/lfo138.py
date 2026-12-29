"""Evaluate the actual patched LFO operator on an isolated work mirror and transmit over the real insert bus."""
from lab97 import *
import os
from unicorn import UC_HOOK_CODE
buf=0x80034000
def half(p,v):u.mem_write(p,struct.pack('>H',v&65535))
def r16(p):return int.from_bytes(u.mem_read(p,2),'big')
def addr(i,k):return buf+34+202*i+2*k
def snd(t):return kit+52+1163*t
def val(t,k,v):call(env['lfo4_on_set'],snd(t),k,(v<<8)&0xffffffff,0)
def packet(t):return r16(0x80005e60+298+146*t)
def initialize():
 u.mem_write(0x80004000,bytes.fromhex('a93c000000204e75'))
 call(0x80004000)
 u.mem_write(buf,bytes(8192))
 u.mem_write(0x80005e60,bytes(2688))
 put(0x80005e60+216,120*120<<16)
 for t in range(16):
  put(0x800052a8+4*t,snd(t))
  u.mem_write(snd(t)+222,b'\x01\0')
  for k in range(3):lfo(t,k,0,64)
def lfo(t,k,target,dep):
 u.mem_write(addr(t,1+8*k),struct.pack('>8H',0x7000,0x100,0x4000,target<<8,0x100,0,0,dep<<8))
def evaluate():
 call(env['env_pre'],buf,0x10000,65535,65535,0x80030000,0x80030100,0)
def transmit():
 call(env['env_tick'])
 return [packet(t) for t in range(16)]
if __name__=='__main__':
 initialize()
 for t in range(16):
  call(env['select97'],snd(t),0,8)
  val(t,127,64)
  lfo(t,t%3,127,80 if t%2==0 else 64)
 hist=[]
 def seen(uc,pc,sz,d):
  p=uc.reg_read(UC_M68K_REG_A7)+4
  hist.append(struct.unpack('>IIIi',bytes(uc.mem_read(p,16))))
 u.hook_add(UC_HOOK_CODE,seen,begin=env['collect105'],end=env['collect105'])
 saved=bytes(u.mem_read(buf+34,202*16))
 evaluate()
 print('events',hist)
 w=transmit();print('MIX',[a&127 for a in w])
 assert all((k&0xf080)==0x5080 for k in w)
 assert len(hist)==16 and {h[0] for h in hist}==set(range(16))
 assert all((w[t]&127)>64 if not t%2 else (w[t]&127)==64 for t in range(16))
 assert saved==bytes(u.mem_read(buf+34,202*16))
 print('16 full LFO captures and output words. No ordinary slot touched PASS')
