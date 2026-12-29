from snap55_ref import anchor,expected
from op4_coldfire import *
from op4_layout import raw,labels,extra_labels,tops,packed
import json
from unicorn import UC_HOOK_CODE
out=Path('../benchmarks/op4')
sy=json.loads((out/'hw41/symbols.json').read_text())
import wave_layout as w
oid=w.ids[:22]
raw=w.raw
snd=kit+52
u.mem_write(snd+222,bytes([7]))
call(sy['wr_names'])
assert call(0x400c24d2,7)==3
for page in range(3):
 desc=call(0x400c24ee,7,page)
 records=[rd(desc+8+4*j) for j in range(8)]
 print(bytes(u.mem_read(rd(desc),12)).split(bytes(1))[0],records)
 assert records==(oid+[0,0])[page*8:page*8+8]
mask_addr=rd(0x40039572)
dest=[]
for slot in range(25,65):
 rec=call(0x400dc02a,slot,7,0)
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
print('MOD 32 IDs in page order')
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
screens=[]

for page in range(3):
 pixels=set();texts=[]
 screen()
 print(page,texts)
 assert len(texts)>=(6 if page==2 else 8) and len(pixels)>45
 for i in range(6 if page==2 else 8):
  j=page*8+i
  call(rd(0x468fffcc+60*oid[j]+52),raw(j,patch[j]),0x80061000)
  put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
  texts=[]
  screen()
  assert string(0x80061000) in [t for x,y,t in texts if x==33+26*(i%4) and (y>=27)==(i<4)],(i,j,texts,string(0x80061000))
  put(sy['smp_knob_code'],0)
 screens.append(dict(page=page,pixels=sorted(pixels),labels=texts))
(out/'hw41/wave.json').write_text(json.dumps(screens))
ps=0x80040000
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)

for page in range(3):
 for v in range(128):
  patch[page*8:page*8+8]=[min((i*37+v)%128,{16:3,23:1,24:3}.get(page*8+i,127)) for i in range(8)]
  pixels=set();texts=[]
  screen()
  assert all(x in [33,59,85,111] and y in [0,27] for x,y,t in texts) and len(texts)>=6
print('512 drawings within 20..124')
seq=0
def turn(j,x,d,age=0):
 global seq
 seq+=1
 slot=w.slots[j]
 u.mem_write(snd+20+2*slot,struct.pack('>H',x<<8))
 for name,z in [('op_event',seq),('smp_knob_d',d),('smp_knob_code',1+j%8),('smp_knob_at',rd(0x4058E8D4)-age)]:put(sy[name],z&0xffffffff)
 call(0x40037b74,ps,oid[j],0x7f00 if d>0 else 0,0,0,1,1)
 return call(0x4003713c,ps,oid[j])>>8
for j in range(22):
 if j in (8,15):continue
 top={16:3,23:1,24:3}.get(j,127)
 def coarse(k):return raw(j,k)>>8
 for sign in (-1,1):
  for k in range(top+1):
   expected=coarse(max(0,min(top,k+sign)))
   got=turn(j,coarse(k),sign)
   assert got==expected,(j,k,sign,got,expected)
  for mag,step in [(2,1),(3,1),(4,1),(8,2),(9,2),(127,2)]:
   if top<=7:
    k=1 if sign<0 else 0
    assert turn(j,coarse(k),sign*mag)==coarse(k+sign),j
   else:
    assert turn(j,40,sign*mag)==40+step*sign,j
    catch=j in (3,4,6,13,14,15,18,19)
    assert turn(j,64-sign,sign*mag)==(64 if catch else 64+sign*(step-1)),j
put(sy['smp_func_held'],1)
for x in range(128):
 for direction in [-1,1]:
  valid=[v for v in w.anchors if (v-x)*direction>0]
  expected=min(valid,key=lambda v:abs(v-x)) if valid else x
  for step in (1,12):
   got=turn(0,x,step*direction)
   assert got==expected,(x,direction,step,got,expected)
page=0;patch=w.defaults.copy()
for x,label in zip(w.anchors,w.bases):
 patch[0]=x
 texts=[];pixels=set()
 screen()
 assert texts[0][-1]==label and texts[4][-1] in ('CPU','SKIP') and texts[3][-1]=='--',texts
for j,points in [(6,[0,32,64,96,127]),(12,[0,42,84,127]),(9,[0,18,36,54,73,91,109,127])]:
 for x in range(128):
  for direction in [-1,1]:
   valid=[v for v in points if (v-x)*direction>0]
   expected=min(valid,key=lambda v:abs(v-x)) if valid else x
   assert turn(j,x,direction*12)==expected,(j,x,direction)
for j in (9,12,13,14):
 for x in range(128):
  call(rd(0x468fffcc+60*oid[j]+52),x<<8,0x80061000)
  sync=1+x/18 if x<=54 else 4+(x-54)/19 if x<73 else 5+(x-73)/18
  expected={13:str(x),14:str(x),9:f'{sync:.2f}',12:{0:'SIN',42:'TRI',84:'SAW',127:'SQR'}.get(x,str(x))}[j]
  assert string(0x80061000)==expected,(j,x,expected,string(0x80061000))
print('All 512 OSC2 labels, WAV and SYNC FUNC snaps OK')
put(sy['smp_func_held'],0)
for x in range(128):
 for direction in [-1,1]:
  assert turn(0,x,12*direction)==min(127,max(0,x+2*direction))
print('BASE all 128 values, normal fast crossings, FUNC +/- slow and fast, labels with meter OK')
assert turn(2,30,1,31)==127
print('All 22 knob ranges, both directions, acceleration boundaries, detents and stale event OK')
u.mem_write(0x80004000,bytes.fromhex('a93c000000204e75'))
call(0x80004000)
buf=0x80020000
for j in range(3):
 dest=params[11+8*j][0]
 u.mem_write(buf,bytes(4096))
 u.mem_write(buf+34+2*dest,b'\x40\0')
 u.mem_write(buf+36+16*j,struct.pack('>8H',0x7000,0x100,0x4000,dest<<8,0x100,0,0,0x5000))
 y=[]
 for t in range(5):
  call(0x40137726,buf,0x10000,65535,65535,0x80030000,0x80030100,0)
  y.append(int.from_bytes(u.mem_read(buf+34+dest*2,2),'big'))
 print('LFO',j+1,dest,y)
 assert len(set(y))>1
# Exercise each slot with each LFO and then all 3 simultaneously.
for j in range(3):
 changed=[]
 for dest in w.slots[:22]:
  u.mem_write(0x4463ed18,bytes(0x1800))
  u.mem_write(buf,bytes(4096))
  u.mem_write(buf+34+2*dest,b'\x40\0')
  u.mem_write(buf+36+16*j,struct.pack('>8H',0x7000,0x100,0x4000,dest<<8,0x100,0,0,0x5000))
  call(0x40137726,buf,0x10000,65535,65535,0x80030000,0x80030100,0)
  if u.mem_read(buf+34+2*dest,2)!=b'\x40\0':changed.append(dest)
 print('Changed',j+1,len(changed))
 assert len(changed)==22

for j in (8,15):
 for q in [-6400,-6399,-1234,-50,-1,0,1,50,1234,6299,6300]:
  x=w.raw(j,64+q/100)
  call(rd(0x468fffcc+60*oid[j]+52),x,0x80061000)
  assert string(0x80061000)==f'{q/100:.2f}',(q,string(0x80061000))
  for sign in (-1,1):
   for mag,step in [(1,1),(3,1),(6,5),(10,10),(127,None)]:
    seq+=1
    u.mem_write(snd+20+2*w.slots[j],struct.pack('>H',x))
    for name,z in [('op_event',seq),('smp_knob_d',sign*mag),('smp_knob_code',1+j%8),('smp_func_held',int(step is None)),('smp_knob_at',rd(0x4058E8D4))]:put(sy[name],z&0xffffffff)
    call(0x40037b74,ps,oid[j],0x7f00 if sign>0 else 0,0,0,1,1)
    y=call(0x4003713c,ps,oid[j])
    v=q+sign*step if step else anchor(q,sign,list(range(-6000,6001,1200)))
    v=0 if step and q*v<0 else max(-6400,min(6300,v))
    assert y==w.raw(j,64+v/100),(q,sign,mag,y,v)
 put(sy['smp_func_held'],0)
 print('TUNE/TUNE2 cent steps, acceleration, FUNC octave and display OK',j)

seen=set()
for v in range(128):
 call(rd(0x468fffcc+60*oid[6]+52),v<<8,0x80061000)
 s=string(0x80061000)
 assert abs(float(s)-(v-64)/(128 if v<64 else 126))<=.000501
 seen.add(s)
assert len(seen)==128
print('SHIFT 128 labels OK')
