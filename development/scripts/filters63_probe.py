from pathlib import Path
exec(Path('scripts/grid63_probe.py').read_text().split('frames=[]')[0])
t=5;init(t);page=1
frames=[]
for a,b in [(0,127),(0,40),(20,90),(64,20),(90,100),(127,127),(127,0),(0,0)]:
 u.mem_write(c+32,bytes(1024))
 call(0x40016dbc,view,c,2,0,a,b)
 data=u.mem_read(c+32,1024)
 p={(i//8,i%8*8+j) for i,x in enumerate(data) if x for j in range(8) if x&(128>>j)}
 print(a,b,len(p),min(p),max(p))
 frames.append(p)
png('stock-probe',frames,2,3)
