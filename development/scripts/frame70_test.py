from pathlib import Path
exec(Path('scripts/west_frame.py').read_text().split('for v in [w.defaults')[0])
from pages69 import equalizer,pulse
from dnfw.perc import machines as M
u.mem_write(snd+223,b'\7')
obj=0x80020000;vt=obj+256;buf=obj+1024
put(obj,vt);put(vt+36,obj+512);put(obj+512,0x70014e75)
for j,(name,full,slot,lo,hi,init) in enumerate(pulse+equalizer,333):
 assert call(0x400dbcc4,j)==slot,(j,slot,call(0x400dbcc4,j))
 for v in range(lo,hi+1):
  u.mem_write(buf,bytes(64))
  call(0x40036692,obj,j,v<<8,buf)
  text=bytes(u.mem_read(buf,64)).split(b'\0')[0]
  assert text.strip()==str(v).encode(),(j,text)
print('All 16 native formatters PASS')
for j,v in enumerate([20,72,115,48,59,107,94,15],341):
 call(0x40037b74,ps,j,v<<8,0,0,1,1)
call(0x40037b74,ps,72,110<<8,0,0,1,1)
frame()
addr=0x80005e60
def val(slot):return rd(addr+M.frame_offset(slot))>>16
print('transport',[(k,M.frame_offset(k),val(k)>>8) for k in (66,67,68,69,71,72,73,74,90)])
for j,(_,__,slot,*_) in enumerate(equalizer,341):
 assert val(slot)==call(0x4003713c,ps,j)
assert val(90)==110<<8
for j,v in enumerate([5,1,0,0,0,1,1,127],333):call(0x40037b74,ps,j,v<<8,0,0,1,1)
for b in range(8):
 frame()
 put(addr+34,65536 if not b else 0)
 call(env['env_tick'])
 print(b,val(90))
assert val(90)==0
call(0x40037b74,ps,340,0,0,0,1,1);frame();call(env['env_tick']);assert val(90)==110<<8
print('Pulse Gate after VOL, Parametric EQ all 8 words OK')
