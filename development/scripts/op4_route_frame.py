"""HW2 real parameter setter and LFO wrapper, manual sound-to-mirror copy, isolated SHARC voice."""
from op4_test import *
import op4_coldfire as cf
from op4_layout import extra_ids,raw
u=cf.u;put=cf.put;call=cf.call;ps=0x80040000;snd=cf.kit+52
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
mirror=0x800068e4
put(0x800052a8,snd)
call(json.loads((out/'hw14/symbols.json').read_text())['wr_names'])
u.mem_write(0x80004000,bytes.fromhex('a93c000000204e75'))
call(0x80004000)
def run(v):
 for j,rec in enumerate([r[1] for r in params]+extra_ids):
  call(0x40037b74,ps,rec,raw(j,v[j]) if j<40 else v[j]<<8,0,0,1,1)
 u.mem_write(mirror+34,bytes(u.mem_read(snd+20,202)))
 call(cf.rd(0x400272d6),mirror,0x10000,65535,65535,0x80030000,0x80030100,0)
 frame=bytes(u.mem_read(mirror+84,80))
 for i,(slot,*_) in enumerate(params):
  got=struct.unpack_from('>H',frame,2*(slot-25))[0]
  assert got==packed(i,v),(i,slot,got,packed(i,v))
 return play(mem,v,2,frame=frame)[0]
if __name__=='__main__':
 v=bytearray(patch)
 for case in ['Mac','diagnostic']:
  if case=='diagnostic':
   v[0]=9;v[4]=64;v[5]=80;v[7]=2
   for i in range(4):v[8+8*i:16+8*i]=bytes([0,3+4*i,64,100 if i<2 else 0,0,85,127,64])
  x=run(v)
  for j in [19,5]:
   w=v.copy();w[j]=0
   y=run(w)
   delta=max(abs(a-b) for a,b in zip(x,y))
   print(case,'mute',j,'delta',delta,flush=True)
   assert delta>.001
