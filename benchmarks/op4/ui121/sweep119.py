"""Check the assembled handlers using the 128x64 native bitmap and user controls."""
from pathlib import Path
exec(Path(__file__).with_name('proof119.py').read_text().split('aa=[')[0])
def held(flag):
 put(sy['smp_syn_values'],int(flag));put(sy['smp_held_lo'],4*int(flag))
def caption(machine,i,v):
 if not i:return f'{v-64:.2f}'
 if machine==16:
  if 4<=i<=7:return {0:'SIN',42:'TRI',84:'SAW',127:'SQR'}.get(v,str(v))
  if 8<=i<=11:
   a=(48*v+63)//127-24
   return f'{a:+d}' if a else '0'
 if machine==17 and i in (4,5):return f'{v-64:+d}' if v!=64 else '0'
 return str(v)
names=[['TUN','X','Y','DET','W.A','W.B','W.C','W.D','INTA','INTB','INTC','INTD','LV.A','LV.B','LV.C','LV.D'],
       ['TUN','CTR','WID','AMT','ODD','TLT','INH','LEV','H1','H2','H3','H4','H5','H6','H7','H8']]
check=0
for machine in (16,17):
 paint(machine,0)
 for k,id in enumerate(dr.ids[:16]):
  record=0x468fffcc+60*id
  name=bytes(u.mem_read(rd(record+48),20)).split(b'\0')[0].decode()
  assert name==names[machine-16][k],(machine,k,name)
  title=bytes(u.mem_read(rd(record+40),30)).split(b'\0')[0].decode()
  assert title and len(title)<=18
  for n in range(128):
   res=0x8006c000
   u.mem_write(res,b'?'*20)
   call(rd(record+52),n<<8,res)
   out=bytes(u.mem_read(res,20)).split(b'\0')[0].decode()
   assert out==caption(machine,k,n),(machine,k,n,out)
   assert u.mem_read(res+10,10)==b'?'*10
   check+=1
 print(machine,'header captions verified')
 for pg in range(2):
  orig=paint(machine,pg)
  for i in range(8):
   cx=33+26*(i%4);yy=27 if i<4 else 0
   shared=not pg and (i in (1,2) or (machine==17 and i==3))
   mark={(x,y)for x in range(cx-11,cx+12)for y in range(yy,yy+(7 if shared else 26))}
   cur=paint(machine,pg,locks=[i])
   assert (cur^orig)==mark,(machine,pg,i,len(cur^orig),len(mark))
   for n in [0,1,42,63,64,84,127]:
    vals={pg*8+i:n}
    state=paint(machine,pg,vals)
    turn=paint(machine,pg,vals,focus=i+1)
    assert all(cx-12<=x<=cx+12 and yy<=y<=yy+5 for x,y in (state^turn)),(machine,pg,i,n,sorted(state^turn)[:10])
    assert (state!=turn) == (not (machine==16 and pg and i<4))
  held(True)
  for i in range(128):
   vals={k:(i+17*k)%128 for k in range(16)}
   mode=paint(machine,pg,vals)
   assert all(any(abs(x-(33+26*(j%4)))<10 and (27 if j<4 else 0)<=yy<=(31 if j<4 else 4) for x,yy in mode)for j in range(8))
   if (i%8==0):paint(machine,pg,vals,cpu=True,locks=[0,1,2,3,4,5,6,7])
  held(False)
  print(machine,pg,'128 native held SYN frames, 8 individual p-lock masks and localized encoder changes PASS')
print('Header values',check,'PASS')
# Isolate every partial and check it affects only its own stem on p1.
zero={**{i:0 for i in range(8,16)},3:0}
base=paint(17,0,zero)
for i in range(8):
 one=paint(17,0,{**zero,i+8:127})
 diff=one^base
 assert diff and all(52+9*i<=x<=54+9*i and 35<=y<=44 for x,y in diff),(i,diff)
print('Each of 8 isolated partials affects exactly its own bar PASS')
