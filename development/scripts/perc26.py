from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
t=5
u.mem_write(kit+52+222,bytes([5]))
for fn in ['smp_dsp_load','smp_skipped_any']:
 u.mem_write(sy[fn],bytes.fromhex('4e75'))
def meter(uc,addr,size,_):uc.reg_write(UC_M68K_REG_D0,75 if addr==sy['smp_dsp_load'] else skip)
for fn in ['smp_dsp_load','smp_skipped_any']:
 a=sy[fn];u.hook_add(UC_HOOK_CODE,meter,begin=a,end=a)
sample=[]
for code in range(14):
 v=(128*code+33)//34
 u.mem_write(kit+52+20+2*38,struct.pack('>H',v<<8))
 for page in [0,1]:
  desc=call(0x400c24ee,5,page)
  words={rd(desc+8+4*j):0x4000 for j in range(8)}
  words[252]=v<<8
  p=render()
  if not code:sample.append(p)
  put(sy['smp_func_held'],1)
  for skip in [0,1]:
   q=render()
   assert all(22<=x<=44 and 27<=y<=33 for x,y in p^q),(code,page,skip)
   if not code:sample.append(q)
  put(sy['smp_func_held'],0)
  assert render()==p
png('perc26',sample,3,3)
print('14 models, both pages, FUNC load/SKIP and release OK')
