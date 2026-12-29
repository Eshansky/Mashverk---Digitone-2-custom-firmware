from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0].replace('HW43','HW44'))
def icon(fn,k):
 u.mem_write(c+32,bytes(1024));call(fn,0,k<<8,c,50,12,0)
 return {(x-50,y-12) for x in range(128) for y in range(64) if rd(c+32+8*x+4*(y//32))&(1<<(31-y%32))}
for fn in [0x400bd994,0x400bce6e,0x400bcb02]:
 a=icon(fn,1)
 for y in reversed(range(19)):print(''.join('#' if (x,y) in a else ' ' for x in range(20)))
