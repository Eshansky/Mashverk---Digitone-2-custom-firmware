from pathlib import Path
exec(Path(__file__).with_name('preview137.py').read_text())
def label(id,ofs):return bytes(u.mem_read(rd(0x468fffcc+60*id+ofs),30)).split(b'\0')[0].decode('ascii')
def title():return bytes(u.mem_read(rd(rec137),13)).split(b'\0')[0]
def show(s,a,d,l=(),rst=0):
 f=draw137(s,a,d,l,rst)
 print('CFG',title(),s,a,d,[(label(i,40),label(i,48))for i in [322,323]],len(f))
 assert all(18<=x<=124 and 0<=yy<54 for x,yy in f)
 return f
figs=[show(0,(20,70,83,53),90),show(1,(20,70,83,53),90),show(16,(2,4,120,24),67,(),1),show(2,(50,60,64,127),90,[322,328]),show(16,(0,0,0,0),90),show(16,(127,127,127,127),67)]
png('First137',figs,2,5)
