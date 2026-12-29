from snap55_ref import anchor,expected
import sys
ty=14
import drum_layout
base=drum_layout.raw
def epraw(i,v):return base(1,v) if i==8 else round(v*256)
from op4_coldfire import *
from op4_layout import raw,labels,extra_labels,tops,packed
import json
from unicorn import UC_HOOK_CODE
out=Path('../benchmarks/op4')
sy=json.loads((out/'hw41/symbols.json').read_text())
import drum_layout as w;w.top[1]=127;w.top[8]=3;w.raw=epraw
N=w.count(ty);oid=w.ids[:N]
raw=w.raw
snd=kit+52
u.mem_write(snd+222,bytes([ty]))
call(sy['wr_names'])
assert call(0x400c24d2,ty)==N//8
for page in range(N//8):
 desc=call(0x400c24ee,ty,page)
 records=[rd(desc+8+4*j) for j in range(8)]
 print(bytes(u.mem_read(rd(desc),12)).split(bytes(1))[0],records)
 assert records==w.ids[page*8:page*8+8]
mask_addr=rd(0x40039572)
dest=[]
for slot in range(25,65):
 rec=call(0x400dc02a,slot,ty,0)
 assert rec==ids[slot-25],(slot,rec)
 assert rd(0x468fffcc+60*rec+4)==slot
 if call(mask_addr,rec)&0x1e00==0x1e00:dest.append(rec)
assert sorted(dest)==sorted(oid),dest
v=0x80060000
put(v,v+8,v+8+4*(N+2))
put(v+8,N,*sorted(dest),60)
call(sy['op_sort'],v)
assert [rd(v+12+4*j) for j in range(N)]==oid
assert all(call(sy['op_group'],r)==1 for r in dest)
print(f'MOD {N} IDs in page order')
def string(a):return bytes(u.mem_read(a,16)).split(bytes(1))[0].decode()
view=0x80070000
put(view,view+256)
put(view+256+132,view+512)
put(view+256+184,view+516)
patch=w.defaults[w.types.index(ty)].copy()
def hook(uc,addr,size,_):
 a=uc.reg_read(UC_M68K_REG_A7)
 def arg(i):return rd(a+4+4*i)
 if addr==view+512:uc.reg_write(UC_M68K_REG_D0,page)
 elif addr==0x4006538e:
  j=oid.index(arg(1))
  uc.reg_write(UC_M68K_REG_D0,raw(j,patch[j]) if j<40 else patch[j]<<8)
 elif addr==0x40113b90:
  assert 20<=arg(1)<=124 and 0<=arg(2)<=52,(arg(1),arg(2))
  pixels.add((arg(1),arg(2)))
 elif addr==0x40115668:
  if page==1 and arg(3)==40:
   assert arg(2)==33 and string(arg(8))==['IMP','SINE','WOOD','PLST'][patch[8]]
   clicklabels.add(string(arg(8)))
  else:texts.append((arg(2),arg(3),string(arg(8))))
for addr in (view+512,view+516,0x4006538e,0x40113b90,0x40115668,0x4006598a):
 u.mem_write(addr,bytes.fromhex('4e75'))
 u.hook_add(UC_HOOK_CODE,hook,begin=addr,end=addr)
canvas=0x80066000
put(canvas,0,128,64,2,canvas+32)
for a in [0x42430000,0x44640000,0x44500000,0x40290000]:
 u.mem_write(a,(out/('hw41/%08x.bin'%a)).read_bytes())
u.mem_write(0x42431a6c,b'\0')
def screen():
 u.mem_write(canvas+32,bytes(1024))
 call(sy['wr_page_draw'],view,canvas)
 data=u.mem_read(canvas+32,1024)
 for i,b in enumerate(data):
  if b:
   pixels.update((i//8,i%8*8+j) for j in range(8) if b&(128>>j))
 assert all(20<=x<=124 and 0<=y<=52 for x,y in pixels)
seen=set()
screens=[];clicklabels=set()

for page in range(N//8):
 pixels=set();texts=[]
 screen()
 print(page,texts)
 assert len(texts)==8 and len(pixels)>35
 captions=texts.copy()
 normal=pixels.copy()
 for i in range(8):
  j=page*8+i
  call(rd(0x468fffcc+60*oid[j]+52),raw(j,patch[j]),0x80061000)
  put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
  texts=[];pixels=set()
  screen()
  assert string(0x80061000) in [t for x,y,t in texts if x==33+26*(i%4) and (y>=27)==(i<4)],(i,j,texts,string(0x80061000))
  assert pixels==normal
  assert [t for l,t in enumerate(texts) if l!=i]==[t for l,t in enumerate(captions) if l!=i]
  assert texts[i][:2]==(33+26*(i%4),27 if i<4 else 0)
  put(sy['smp_knob_code'],0)
 screens.append(dict(page=page,pixels=sorted(pixels),labels=texts))
(out/f'hw41/dr{ty}.json').write_text(json.dumps(screens))
ps=0x80040000
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)

for page in range(N//8):
 variants=[set() for _ in range(8)]
 for v in range(128):
  patch[:]=[(i*37+v)%(w.top[i]+1) for i in range(N)]
  pixels=set();texts=[]
  screen()
  assert all(x in [33,59,85,111] and y in [0,27] for x,y,t in texts) and len(texts)>=6
  for i in range(8):
   cx=33+26*(i%4);cy=(27 if i<4 else 0)+16
   variants[i].add(frozenset((x,y) for x,y in pixels if abs(cx-x)<=10 and abs(cy-y)<=8))
 print('states',list(map(len,variants)))
 assert all(len(q)>=(2 if page==0 and i==1 else 4) for i,q in enumerate(variants) if page!=1 or i!=0)
print(f'{N*16} drawings within 20..124')
assert len(clicklabels)==4
seq=0
def turn(j,x,d,age=0):
 global seq
 seq+=1
 slot=w.slots[j]
 u.mem_write(snd+20+2*slot,struct.pack('>H',x))
 for name,z in [('op_event',seq),('smp_knob_d',d),('smp_knob_code',1+j%8),('smp_knob_at',rd(0x4058E8D4)-age)]:put(sy[name],z&0xffffffff)
 call(0x40037b74,ps,oid[j],0x7f00 if d>0 else 0,0,0,1,1)
 return call(0x4003713c,ps,oid[j])
for func in (0,1):
 put(sy['smp_func_held'],func)
 for j in range(N):
  for d in (-127,-8,-7,-4,-1,1,4,7,8,127):
   sign=1 if d>0 else -1
   if j==0:
    step=1200 if func else 1 if abs(d)<4 else 5 if abs(d)<8 else 10
    assert turn(j,raw(j,64),d)==raw(j,64+sign*step/100)
   else:
    step=1 if w.top[j]<127 else 16 if func else 1 if abs(d)<8 else 2
    for x in [0,w.top[j]//2,w.top[j]]:
     y=min(w.top[j],max(0,x+step*sign));y=expected(ty,j,x,sign,y) if func else y
     if j==2 and func:
      y=next((k for k in ([0,21,42,64,85,106,127][::sign]) if (k-x)*sign>0),x)
     if j in (6,14) and not func and (x-64)*(y-64)<0:y=64
     assert turn(j,raw(j,x),d)==raw(j,y),(j,x,d,y)
print('Drum selectors, level, pitch and FUNC OK')
put(sy['smp_func_held'],0)
for x in range(128):
 j=2
 call(rd(0x468fffcc+60*oid[j]+52),raw(j,x),0x80061000)
 assert string(0x80061000)==str(x)
 for d in (-1,1):
  assert turn(j,raw(j,x),d)==raw(j,max(0,min(127,x+d)))
print('All 128 PENV readouts and both encoder directions OK')
