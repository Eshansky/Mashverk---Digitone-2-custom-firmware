from op4_coldfire import *
from op4_layout import raw,labels,extra_labels,tops,packed
import json
from unicorn import UC_HOOK_CODE
out=Path('../benchmarks/op4')
sy=json.loads((out/'hw35/symbols.json').read_text())
import ana_layout as w
oid=w.ids
raw=w.raw
snd=kit+52
u.mem_write(snd+222,bytes([10]))
call(sy['wr_names'])
assert call(0x400c24d2,10)==3
for page in range(3):
 desc=call(0x400c24ee,10,page)
 records=[rd(desc+8+4*j) for j in range(8)]
 print(bytes(u.mem_read(rd(desc),12)).split(bytes(1))[0],records)
 assert records==w.page_ids[page*8:page*8+8]
mask_addr=rd(0x40039572)
dest=[]
for slot in range(25,65):
 rec=call(0x400dc02a,slot,10,0)
 assert rec==ids[slot-25],(slot,rec)
 assert rd(0x468fffcc+60*rec+4)==slot
 if call(mask_addr,rec)&0x1e00==0x1e00:dest.append(rec)
assert sorted(dest)==sorted(oid),dest
v=0x80060000
put(v,v+8,v+8+4*24)
put(v+8,22,*sorted(dest),60)
call(sy['op_sort'],v)
assert [rd(v+12+4*j) for j in range(22)]==oid
assert all(call(sy['op_group'],r)==1 for r in dest)
print('MOD 22 IDs in page order')
def string(a):return bytes(u.mem_read(a,16)).split(bytes(1))[0].decode()
view=0x80070000
put(view,view+256)
put(view+256+132,view+512)
put(view+256+184,view+516)
patch=w.defaults.copy()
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
  texts.append((arg(2),arg(3),string(arg(8))))
for addr in (view+512,view+516,0x4006538e,0x40113b90,0x40115668,0x4006598a):
 u.mem_write(addr,bytes.fromhex('4e75'))
 u.hook_add(UC_HOOK_CODE,hook,begin=addr,end=addr)
for addr in (0x401157fc,0x40115ca8,0x400bd206,0x400bc414):
 u.mem_write(addr,bytes.fromhex('4e75'))
seen=set()
screens=[]

for page in range(3):
 pixels=set();texts=[]
 call(sy['wr_page_draw'],view,0)
 print(page,texts)
 assert len(texts)>=(8 if page==1 else 7) and len(pixels)>35
 for i in range(8 if page==1 else 7):
  j=8*page+i-int(page>0)
  call(rd(0x468fffcc+60*oid[j]+52),raw(j,patch[j]),0x80061000)
  put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
  texts=[]
  call(sy['wr_page_draw'],view,0)
  assert string(0x80061000) in [t for x,y,t in texts if x==33+26*(i%4) and (y>=27)==(i<4)],(i,j,texts,string(0x80061000))
  put(sy['smp_knob_code'],0)
 screens.append(dict(page=page,pixels=sorted(pixels),labels=texts))
(out/'hw35/ana.json').write_text(json.dumps(screens))
ps=0x80040000
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)

for page in range(3):
 for v in range(128):
  patch[:]=[min((i*37+v)%128,w.top[i]) for i in range(22)]
  pixels=set();texts=[]
  call(sy['wr_page_draw'],view,0)
  assert all(x in [33,59,85,111] and y in [1,46] for x,y,t in texts) and len(texts)>=6
print('384 drawings within 23..120')
seq=0
def turn(j,x,d,age=0):
 global seq
 seq+=1
 slot=w.slots[j]
 u.mem_write(snd+20+2*slot,struct.pack('>H',x))
 for name,z in [('op_event',seq),('smp_knob_d',d),('smp_knob_code',1+j if j<7 else j-6 if j<15 else j-14),('smp_knob_at',rd(0x4058E8D4)-age)]:put(sy[name],z&0xffffffff)
 call(0x40037b74,ps,oid[j],0x7f00 if d>0 else 0,0,0,1,1)
 return call(0x4003713c,ps,oid[j])
for func in (0,1):
 put(sy['smp_func_held'],func)
 for j in range(1,22):
  for d in (-30,-7,-1,1,7,30):
   for x in set((0,w.top[j]//2,w.top[j])):
    sign=1 if d>0 else -1
    step=1 if w.top[j]<100 else 1 if abs(d)<8 else 2
    if func:step=16 if w.top[j]>=127 else 1
    y=min(w.top[j],max(0,x+step*sign))
    got=turn(j,raw(j,x),d)
    assert got==raw(j,y),(j,d,x,got,y)
put(sy['smp_func_held'],0)
for j in (5,8,14):
 for d in (-127,127):
  for x in range(w.top[j]+1):
   assert turn(j,raw(j,x),d)==raw(j,max(0,min(w.top[j],x+(1 if d>0 else -1))))
for ty,n in [(6,6),(7,3),(8,4),(9,5),(10,3),(5,2),(0,0),(10,3)]:
 u.mem_write(snd+222,bytes([ty]))
 call(sy['wr_names'])
 if n:assert call(0x400c24d2,ty)==n
print('ANA 22 encoders and track switches OK')
for k,label in [(0,'OFF'),(1,'0.4%'),(127,'50%')]:
 call(rd(0x468fffcc+60*oid[1]+52),raw(1,k),0x80061000)
 assert string(0x80061000)==label,string(0x80061000)
for func in (0,1):
 put(sy['smp_func_held'],func)
 for cents in (0,1200,5199,6399,6400,6401,7612,12700):
  for d in (-30,-7,-4,-1,1,4,7,30):
   step=1200 if func else 1 if abs(d)<4 else 5 if abs(d)<8 else 10
   y=max(0,min(12700,cents+(step if d>0 else -step)))
   if not func and (cents-6400)*(y-6400)<0:y=6400
   got=turn(0,raw(0,cents/100),d)
   assert got==raw(0,y/100),(func,cents,d,got,y)
   call(rd(0x468fffcc+60*oid[0]+52),got,0x80061000)
   assert string(0x80061000)==f'{(y-6400)/100:.2f}',(got,string(0x80061000))
print('ANA TUN sweep, fractional display, crossing zero and FUNC octaves OK')
