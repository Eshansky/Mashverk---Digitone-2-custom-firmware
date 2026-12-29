from op4_coldfire import *
import json,wave_layout as w
out=Path('../benchmarks/op4')
sy=json.loads((out/'hw41/symbols.json').read_text())
ps=0x80040000;snd=kit+52
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
mirror=0x800068e4
put(0x800052a8,snd)
u.mem_write(snd+222,bytes([7]))
call(sy['wr_names'])
u.mem_write(0x80004000,bytes.fromhex('a93c000000204e75'))
call(0x80004000)
def frame():
 u.mem_write(mirror+34,bytes(u.mem_read(snd+20,202)))
 call(rd(0x400272d6),mirror,0x10000,65535,65535,0x80030000,0x80030100,0)
 u.reg_write(UC_M68K_REG_A2,mirror)
 u.reg_write(UC_M68K_REG_D6,0x80060000)
 u.reg_write(UC_M68K_REG_A7,sp)
 u.emu_start(0x400274ba,0x400275a2,count=200000)
 assert u.reg_read(UC_M68K_REG_PC)==0x400275a2
 return struct.unpack('>40H',u.mem_read(0x80005e60+218,80))
for v in [w.defaults,[0]*32,[{16:3,23:1,24:3}.get(j,127) for j in range(32)]]:
 for j,rec in enumerate(w.ids):
  call(0x40037b74,ps,rec,w.raw(j,v[j]),0,0,1,1)
 vals=frame()
 for j,slot in enumerate(w.slots):
  assert vals[slot-25]==w.raw(j,v[j]),(j,slot,vals[slot-25],w.raw(j,v[j]))
 print('WAVE 32 words match',v[:8])
for j in (8,15):
 for q in (-63.99,-12.34,-.5,-.01,.01,.5,62.99):
  x=w.raw(j,64+q)
  call(0x40037b74,ps,w.ids[j],x,0,0,1,1)
  assert call(0x4003713c,ps,w.ids[j])==x
  assert frame()[w.slots[j]-25]==x
 print('Fractional TUNE setter and frame OK',j)
