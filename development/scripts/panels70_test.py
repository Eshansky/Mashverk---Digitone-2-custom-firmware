from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
page=1;locked=set()
# FX rendering uses the real constructor in track_fx70_test.py.
def mode(n):
 u.mem_write(view+548,bytes([0x70,n,0x4e,0x75]));u.ctl_flush_tb()
mode(12)
stock=list(range(341,349))
words={k:v<<8 for k,v in zip(stock,[98,116,82,121,22,72,108,66])}
b=pixels(rd(0x401e20c4))
print(len(b))
assert len(b)>250
png('parametric',[b],1,5)
u.mem_write(0x40113558,bytes.fromhex('70014e75'));u.ctl_flush_tb()
png('parametric-edit',[pixels(rd(0x401e20c4))],1,6)
u.mem_write(0x40113558,bytes.fromhex('70004e75'));u.ctl_flush_tb()
for i in range(128):
 words={j:i<<8 for j in stock}
 locked={342,345} if i%2 else set()
 z=pixels(rd(0x401e20c4))
 assert min(x for x,y in z)>=20
print('128 EQ frames OK')
