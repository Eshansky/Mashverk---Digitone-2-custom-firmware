from pathlib import Path
exec(Path(__file__).with_name('kits136.py').read_text().split('for n in range(10):')[0])
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob)
 def state():
  return [(u.mem_read(snd(i)+222,1)[0],*[r16(snd(i)+20+2*k) for k in (32,35,36,38,40,41,42,43)]) for i in range(16)]
 print('prior',n,set(x[1:] for x in state()))
 for i in range(16):
  a=snd(i)
  u.mem_write(a+222,bytes([[20,21][i%2]]))
  for k in (32,35,36,38,40,41,42,43):
   v=(i+16*n+3*k)%128
   u.mem_write(a+20+2*k,bytes([v,0]))
 old=state();data=savekit()
 loadkit(blob);loadkit(data)
 assert state()==old,(n,old,state())
print('PASS 160 saved and reloaded sounds incl. slots 32,35,36,38,40,41,42,43 on STRING and LOGIC')
