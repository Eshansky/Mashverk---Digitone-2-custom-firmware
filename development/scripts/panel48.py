"""Feed the actual packed ColdFire queue consumer before calling the stock setter."""
from op4_coldfire import *
from unicorn import UC_HOOK_CODE
import op4_layout as op,chip_layout as ch,west_layout as west,wave_layout as wave,cz17_layout as cz,drum_layout as dr
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
assert not any(k.startswith(('kh_','jmp_hold_say')) for k in sy)
for tag,v in chunks:
 if tag==platform.area.CODE:
  assert b'KB HOLD' not in platform.area.CodeChunk.unpack(v).image
def sustain(*args):raise AssertionError('Unexpected global sustain')
u.hook_add(UC_HOOK_CODE,sustain,begin=0x40126d4a,end=0x40126d4a)
# The queue stub returns the item passed as its argument.
u.mem_write(0x40001928,bytes.fromhex('202f00044e75'))
item=0x80060000
def event(code,value,knob=False):
 data=struct.pack('>B3xIII',int(knob),code,(value&255)<<24 if knob else value,0)
 u.mem_write(item,data)
 assert call(sy['smp_ui_pop'],item)==item
 assert bytes(u.mem_read(item,16))==data
for code,flag in [(23,1),(18,1),(18,9),(18,16),(23,16),(17,1),(23,1),(18,1),(23,16),(18,16),(17,0),(18,1),(18,16)]:event(code,flag)
assert not call(sy['smp_ui_pop'],0)
print('PTN + KEYBOARD passes through, no sustain or synthetic NO',flush=True)
snd=kit+52
ps=0x80040000
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
def turn(j,x,d):
 addr=snd+20+2*slots[j]
 u.mem_write(addr,struct.pack('>H',x))
 knob=op.global_knobs[j] if ty==6 and j<8 else j%8
 event(knob+1,d,True)
 call(0x40037b74,ps,oid[j],0x7f00 if d>0 else 0,0,0,1,1)
 return call(0x4003713c,ps,oid[j])
total=0
for ty,layout,n in [(5,dr,dr.count(5)),(6,op,48),(7,wave,22),(8,ch,32),(9,cz,40),(10,west,32),(11,dr,16),(12,dr,16)]:
 u.mem_write(snd+222,bytes([ty]));call(sy['wr_names'])
 if ty==6:
  slots=op.slot_order+op.extra_slots;oid=[p[1] for p in op.params]+op.extra_ids
 else:slots=layout.slots;oid=layout.ids
 for j in range(n):
  for d in (-127,-8,-7,-1,1,7,8,127):
   sign=1 if d>0 else -1
   if ty==6 and (j in (0,2,3,7,8,16,24,32) or 40<=j<44):
    top=9 if j>=40 else op.tops[j]
    for v in range(top+1):
     nextval=max(0,min(top,v+sign))
     got=turn(j,0x4200+v if j>=40 else op.raw(j,v),d)
     assert got==(nextval<<8 if j>=40 else op.raw(j,nextval)),(ty,j,d,v,got,nextval)
    continue
   if ty==6:
    step=1 if (8<=j<40 and j%8==1) or abs(d)<8 else 2
    for x in (34,64-sign,94):
     y=x+step*sign
     if (j>=44 or j==4 or 8<=j<40 and j%8==2) and (x-64)*(y-64)<0:y=64
     got=turn(j,0x4200|(x^64) if j>=44 else x<<8,d)
     assert got==y<<8,(ty,j,d,x,y,got)
   else:
    # Screen-independent bounds and polarity through real knob events.
    top=layout.top[j] if ty!=7 else (3 if j==16 else 127)
    a=layout.raw(j,0);b=layout.raw(j,top)
    got=turn(j,a if sign>0 else b,d)
    assert a<=got<=b and got!=(a if sign>0 else b),(ty,j,d,a,got,b)
  total+=1
 if ty in (5,7,10,11,12):
  for j in ([8,15] if ty==7 else [0]):
   for func in (0,1):
    event(17,func)
    for d in [-127,-8,-7,-4,-3,-1,1,3,4,7,8,127]:
     step=1200 if func else 1 if abs(d)<4 else 5 if abs(d)<8 else 10
     assert turn(j,64<<8,d)==round((6400+(step if d>0 else -step))*256/100),(ty,j,d,func)
   event(17,0)
 if ty==10:
  for j in (2,4,9,18,23,26,31):
   for d in (-127,127):assert turn(j,(65 if d<0 else 63)<<8,d)==64<<8
 print(ty,n,'knobs OK',flush=True)
assert total==222
print('PANEL PASS')
