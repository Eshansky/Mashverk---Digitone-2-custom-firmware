from pathlib import Path
src=Path('scripts/grid25_test.py').read_text().split('frames=[]')[0].replace('HW42','HW43')
exec(src)
u.mem_write(kit+52+223,b'\x06')
def cell(i,v):
 u.mem_write(c+32,bytes(1024))
 call(0x4006448a,view,c,55,10,i,v<<8,0,0,0,0,0)
 return {(x,y) for x in range(128) for y in range(64) if rd(c+32+8*x+4*(y>>5))&(1<<(31-y%32))}
vals=[0,32,64,96,127]
def row(i):
 return {(x-55+6+25*k,y) for k,v in enumerate(vals) for x,y in cell(i,v)}
png('damp',[row(331)|{(x,y+26) for x,y in row(40)}],1,5)
