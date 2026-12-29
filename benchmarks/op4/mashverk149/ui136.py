from pathlib import Path
exec(Path(__file__).with_name('pages127.py').read_text())
def see(uc,addr,size,unused):
 a=uc.reg_read(UC_M68K_REG_A7);print("CELL",rd(a+20))
u.hook_add(UC_HOOK_CODE,see,begin=0x4006448a,end=0x4006448a)
shots=[]
ids=[321,322,323,325,327,328,324,329]
for source in [0,1,16]:
 words={key:v<<8 for key,v in zip(ids,[20,70,83,53,0,source,90,32])}
 locked=[]
 s=pixels(env['env_draw'])
 assert s and all(18<=x<=124 and 0<=z<54 for x,z in s),[(x,z) for x,z in s if x<18 or x>124 or z>=54][:6]
 shots.append(s)
 locked=[328]
 assert pixels(env['env_draw'])!=s
assert len({frozenset(k) for k in shots})==3
png('MOD136',shots,1,4)
print('PASS source ENV, T1 and T16, locks')
