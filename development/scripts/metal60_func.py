from pathlib import Path
exec(Path('scripts/snap55_panel.py').read_text().split('for t in range(5,15):')[0])
select(12)
for k in range(4):
 u.mem_write(snd+20+2*slots[1],dr.raw(1,k).to_bytes(2,'big'))
 for j in (12,13,14):
  for x in range(128):
   for d in (-127,-1,1,127):
    check(j,x<<8,d,anchor(x,1 if d>0 else -1,[0,32,64,96,127])<<8)
print('METAL FUNC PASS',count,flush=True)
