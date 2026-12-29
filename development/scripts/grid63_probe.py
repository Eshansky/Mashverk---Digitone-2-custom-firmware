from pathlib import Path
src=Path('scripts/preview23.py').read_text().split('from collections')[0]
src=src.replace('REG_D0,2)','REG_D0,page)').replace('REG_D0,(params[custom.index(arg(1))] if arg(1) in custom else params[stock.index(arg(1))] if arg(1) in stock else 0)<<8)','REG_D0,words.get(arg(1),0))')
exec(src)
import west_layout as sc,op4_layout as op,chip_layout as ch,cz17_layout as cz
import zlib
def chunk(n,s):return struct.pack('>I',len(s))+n+s+struct.pack('>I',zlib.crc32(n+s))
def png(name,frames,cols,scale):
 width=cols*132;height=58*((len(frames)+cols-1)//cols)
 data=bytearray([33])*(width*height)
 for k,p in enumerate(frames):
  for y in range(54):
   for x in range(128):
    data[(k//cols*58+2+53-y)*width+132*(k%cols)+x+2]=255 if (x,y) in p else 10
 raw=b''.join((b'\0'+b''.join(bytes([a])*scale for a in data[y*width:(y+1)*width]))*scale for y in range(height))
 Path('../builds/HW63/checks/'+name+'.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',width*scale,height*scale,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b''))
def init(t):
 global words,oid,vals,raw
 u.mem_write(kit+52+222,bytes([t]))
 call(sy['wr_names'])
 if t in (5,11,12):
  import drum_layout as dr
  oid=dr.ids[:dr.count(t)];vals=dr.defaults[dr.types.index(t)];raw=dr.raw
 elif t==6:
  oid=[r[1] for r in op.params]+op.extra_ids
  vals=list(Path('../benchmarks/op4/mac.bin').read_bytes())[:40]+[0,1,2,3,64,32,90,64]
  raw=lambda j,v:op.raw(j,v) if j<40 else v<<8
 else:
  m=[w,ch,cz,sc][t-7]
  oid=m.ids;vals=m.defaults;raw=m.raw
 words={id:raw(j,vals[j]) for j,id in enumerate(oid)}
def render():
 p=pixels(sy['wr_page_draw'])
 assert p and all(19<=x<=124 and 0<=y<54 for x,y in p),(t,page,sorted((x,y) for x,y in p if x<19 or x>124 or y>=54)[:10])
 return p
frames=[]
for t,n in enumerate([6,3,4,5,4],6):
 init(t)
 for page in range(n):
  frames.append(render())
 print(t,len(frames))
png('synths',[frames[i] for i in [6,7,8,9,10,13,14,15,16,17,18,19]],3,3)
png('west',frames[18:20],2,5)
png('all',frames,4,2)
png('sample',[frames[i] for i in [1,5,6,11,15,19,16,17]],2,4)
for t in (5,11,12):
 init(t)
 for page in [0,1]:frames.append(render())
png('drums',frames[22:],2,4)
t=5
init(t)
page=0
words[oid[2]]=103<<8
put(sy['smp_knob_code'],3);put(sy['smp_knob_at'],rd(0x4058E8D4))
focus=render()
put(sy['smp_knob_code'],0)
locked=[oid[2]]
png('focus',[focus,render()],2,4)
locked=[]


t=6
init(t)
page=0
routes=[]
for k in range(12):
 words[oid[0]]=raw(0,k)
 routes.append(render())
assert len(set(map(frozenset,routes)))==12
png('routes',routes,3,2)
page=5
icons=[]
for k in range(10):
 words[oid[40]]=k<<8
 icons.append(frozenset(render()))
assert len(set(icons))==10
values=[]
for page in range(1,5):
 for fixed,frq in [(0,127),(1,127),(1,0)]:
  for i,q in enumerate([fixed,frq,127,127,48,61,72,41]):
   j=page*8+i;words[oid[j]]=raw(j,q)
  values.append(render())
t=7
init(t)
page=2
p=render()
locked=[oid[16],oid[21]]
q=render()
assert p^q=={(x+i,y) for x,h in [(33,27),(59,0)] for i in range(-11,12) for y in range(h,h+26)}
values.append(q)
locked=[]
for t in [7,10]:
 init(t)
 page=int(t==7)
 j=8*page
 words[oid[j]]=0
 put(sy['smp_knob_code'],1)
 put(sy['smp_knob_at'],rd(0x4058e8d4))
 values.append(render())
png('values',values[:3]+values[-5:],2,3)
print('28 pages, 3 drums, 12 routes, 10 waves, 4 operator envelopes, lock masks OK')
put(sy['smp_knob_code'],0)
for t,n in enumerate([2,6,3,4,5,4,2,2],5):
 init(t)
 for page in range(n):
  default=render()
  for i in range(8):
   if (t==7 and page==2 and i>=6):continue
   j=op.global_order[i] if t==6 and page==0 else page*8+i
   locked=[oid[j]]
   q=render()
   graph=(i<4 if t!=6 or page==0 else page<5 and i>=4)
   x=33+26*(i%4);y=27 if i<4 else 0
   if t in (5,11,12):graph=False
   if t in (7,9,10) or (t==8 and page<2):graph=False
   if t==10 and page>=2 and i<3:graph=True
   assert q^default=={(x+dx,y+dy) for dx in range(-11,12) for dy in range(7 if graph else 26)},(t,page,i)
   locked=[]
  put(sy['smp_func_held'],1)
  met=render()
  assert met!=default
  put(sy['smp_func_held'],0)
print('222 synth lock cells, FUNC on 28 pages OK')
# Compare both native bitmaps to actual independent calls on a clear surface.
t=6
init(t)
page=1
for j,fn,x in [(8,0x400bc414,24),(10,0x400bd206,76)]:
 for v in ([0,1] if j==8 else [0,32,64,100,127]):
  words[oid[j]]=raw(j,v)
  p=render()
  u.mem_write(c+32,bytes(1024))
  call(fn,0,v<<8,c,x,34)
  ref={(a,b) for a in range(128) for b in range(64) if rd(c+32+8*a+4*(b//32))&(1<<(31-b%32))}
  assert len(ref)>20 and ref=={(a,b) for a,b in p if x-1<=a<=x+19 and b>=34}
print('Stock RSET and DEP exact pixel checks OK')
png('examples',[frames[0],values[1],frames[6],frames[11],frames[14],frames[18],frames[20],frames[21]],2,3)
