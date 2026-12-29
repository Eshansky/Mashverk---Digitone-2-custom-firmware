from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
page=0;locked=set()
u.mem_write(kit+52+223,b'\x06')
desc=call(0x400c24b0,6)
stock=[rd(desc+8+4*j) for j in range(8)]
assert stock[6]==331
words={k:v<<8 for k,v in zip(stock,[12,64,96,55,80,40,64,80])}
# Simulate active filter selection, run stock FLTR layout, graph and cell code.
for a,d in [(0x4003e41a,0),(view+548,12),(0x400313a6,6),(0x4006e9f2,255)]:
 u.mem_write(a,bytes([0x70,d,0x4e,0x75]))
tmp=0x80054000
put(tmp,0,128,64,2,tmp+32,tmp+1056)
u.mem_write(0x40120264,b"\x20\x3c"+struct.pack(">I",tmp)+b"\x4e\x75")
for a in (0x40113ace,0x401a05c2):u.mem_write(a,b"\x4e\x75")
seen=[]
def tracecell(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 if rd(a+20)==331:seen.append((rd(a+24),rd(a+40)))
u.hook_add(UC_HOOK_CODE,tracecell,begin=0x4006448a,end=0x4006448a)
def flt(v):
 u.mem_write(tmp+32,bytes(2048))
 words[331]=v<<8
 return pixels(0x4006eabe)
images=[flt(i) for i in range(128)]
png('after',[images[i] for i in (0,64,127)],3,4)
print(seen[:2],len(set(map(frozenset,images))))
delta=set.union(*(p^images[0] for p in images))
print('bounds',min(delta),max(delta))
assert seen==[(i<<8,0) for i in range(128)]
assert all(75<=x<98 and 6<=y<=26 for x,y in delta)
assert len(set(map(frozenset,images)))>=24
locked.add(331)
assert flt(64)!=images[64]
print('LPG page OK')
