from lab107 import *
import drum_layout as dr
grid=Path('scripts/grid25_test.py').read_text().split('frames=[]')[0]
pre=Path('scripts/preview23.py').read_text()
pre=pre[:pre.index('def fmt(')]+(y/'fmt.py').read_text()+pre[pre.index('u.mem_write(0x400005e0'):]
pre=pre.replace("Path('../benchmarks/op4/hw41/symbols.json')","(y/'cf/hw41/symbols.json')").replace('../benchmarks/op4/hw41/%08x.bin','../benchmarks/op4/icons113a/fresh/%08x.bin')
grid=grid.replace("Path('scripts/preview23.py').read_text()","pre").replace("../builds/HW74/checks/","../benchmarks/op4/icons113a/")
exec(grid)
t=15;page=0;u.mem_write(kit+52+222,b'\x0f');call(sy['wr_names']);oid=dr.ids
words={id:v<<8 for id,v in zip(oid,[64,66,64,127,64,59,64,0,0,64,0,0])}
src=Path('scripts/panel48.py').read_text()
exec(src[src.index('# The queue stub'):src.index('for code,flag')])
ss=json.loads((y/'symbols.json').read_text())
put(ss['phase'],2)
def slot(n,key,ready=1):
 a=ss['bank']+76*(n-1)
 put(a+4,100 if key else 0)
 if key:u.mem_write(a+12,key.encode()+b'\0')
 put(ss['ready109']+4*(n-1),ready)
for n,key in enumerate(['Sub Bass','', 'Glass Bell 03','Clap_09','Шорох','Room 100%','Midnight Tape Snare v2'],1): slot(n,key)
def pages111():
 global page,locked
 print('page count',call(0x400c24d2,15))
 assert call(0x400c24d2,15)==2
 for i in range(2):
  desc=call(0x400c24ee,15,i)
  ids0=[rd(desc+8+4*k) for k in range(8)]
  print(i,bytes(u.mem_read(rd(desc),16)).split(bytes(1))[0],ids0)
  assert ids0==[[207,212,212,252,253,254,254,255],[257,0,0,245,260,261,258,256]][i]
 slot(24,'HH Closed 1984');slot(34,'PC Naturell Cow')
 words[oid[1]]=(63+24)<<8;words[oid[5]]=(64-34)<<8
 page=0;a=render();page=1;b=render()
 page=0;words[oid[5]]=57<<8;event(6,1,True);d=render()
 words[oid[1]]=65<<8;locked=[oid[1]];event(3,1,True);e=render()
 png('examples',[a,b,d,e],2,5)
 png('pages',[a,b],2,4)
if __name__=='__main__':pages111()
