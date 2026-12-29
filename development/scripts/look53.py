from pathlib import Path
exec(Path('scripts/grid25_test.py').read_text().replace('HW52','HW53').split('frames=[]')[0])
frames=[]
for v in [0,48,100,127]:
 u.mem_write(c+32,bytes(1024))
 for i,r in enumerate([265,279,254,256,263,282,260,264]):
  fn=rd(0x4243325c+r*68+32)
  call(fn,0,v<<8,c,24+26*(i%4),8+(27 if i<4 else 0),0)
 data=u.mem_read(c+32,1024)
 frames.append({(i//8,i%8*8+j) for i,b in enumerate(data) if b for j in range(8) if b&(128>>j)})
png('widgets',frames,2,4)
