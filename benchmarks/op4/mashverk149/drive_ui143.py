from pathlib import Path
exec(Path(__file__).with_name('filterstep140.py').read_text().split('for ft in [0,1,2')[0])
u.mem_write(snd+223,bytes([10]))
print('Acid:',ids())
assert ids()[6]==401
for j,v in zip(ids(),[12,67,80,43,72,86,44,74]):call(0x40037b74,ps,j,v<<8,0,0,1,1)
for v in [0,32,64,96,127]:
 call(0x40037b74,ps,401,v<<8,0,0,1,1)
 w=call(0x4006538e,view,401,ps+3500)&65535
 raw=int.from_bytes(u.mem_read(snd+20+66*2,2),'big')
 print('sent/get/raw',v,w>>8,raw>>8)
 show('DRV'+str(v))
 assert w==raw==v*256
rows=[ids()]
for d in [1,-1]:
 call(0x40037b74,ps,401,64<<8,0,0,1,1)
 for tick in range(8):
  dx=delta(0,6,10*d)
  if dx:break
 print('direction',d,dx);assert dx*d>0
print('PASS direct knob, 401 -> 66')
