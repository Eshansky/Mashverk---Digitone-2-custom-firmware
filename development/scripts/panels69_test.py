from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0])
page=1;locked=set()
# FX rendering uses the real constructor in track_fx69_test.py.
def mode(n):
 u.mem_write(view+548,bytes([0x70,n,0x4e,0x75]));u.ctl_flush_tb()
mode(12)
stock=list(range(341,349))
words={k:v<<8 for k,v in zip(stock,[84,64,55,90,64,60,64,15])}
b=pixels(rd(0x401e20c4))
print(len(b))
assert len(b)>250
png('PULTEC',[b],1,5)
# Additional render tests
for i in range(128):
 words={j:i<<8 for j in stock}
 locked={342,345} if i%2 else set()
 z=pixels(rd(0x401e20c4))
 assert min(x for x,y in z)>=20
print('128 EQ frames OK')
