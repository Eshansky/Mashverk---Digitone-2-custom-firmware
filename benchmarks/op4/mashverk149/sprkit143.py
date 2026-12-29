from pathlib import Path
exec(Path(__file__).with_name('kits136.py').read_text().split('for n in range(10):')[0])
for n in range(10):
 blob=Path(f'../builds/HW74/checks/pulse-kit{n}.bin').read_bytes()
 loadkit(blob)
 assert all(r16(snd(i)+150)==16384 for i in range(16))
 for i in range(16):
  a=snd(i);call(env['select97'],a,0,(i+n)%9)
  u.mem_write(a+222,bytes([i+5 if i<15 else 0]))
  for j in range(3):u.mem_write(a+28+16*j,bytes([65,0]))
  val(i,107,i+1);val(i,104,65);val(i,108,18)
  u.mem_write(a+150,bytes([(i+n*16)%127+1,0]))
  for q in (75,78):u.mem_write(a+20+2*q,bytes([((n+q+i)&1),0]))
 def state():
  return [(ext(snd(i),6),ext(snd(i),3),ext(snd(i),7),ext(snd(i),13),[r16(snd(i)+k) for k in [28,44,60,150,170,176]]) for i in range(16)]
 old=state();data=savekit()
 loadkit(blob);loadkit(data)
 now=state()
 for i in range(16):assert old[i]==now[i],(n,i,old[i],now[i])
print('PASS 160 sounds spread, LFO1/2/3, MOD, inserts, Follower, RSET and BW routing')
