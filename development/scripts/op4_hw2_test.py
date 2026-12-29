from op4_coldfire import *
from op4_layout import global_order,global_knobs,raw,labels,extra_labels,tops,packed
import json
from unicorn import UC_HOOK_CODE
out=Path('../benchmarks/op4')
sy=json.loads((out/'hw41/symbols.json').read_text())
oid=[p[1] for p in params]+extra_ids
snd=kit+52
def rec(j):return 0x468fffcc+60*oid[j]
def snapshot():
 return [(rd(rec(j)+52),rd(rec(j)+20),bytes(u.mem_read(0x42433260+68*i,16)))for j,i in enumerate(oid)]
snap=snapshot()
call(sy['wr_names'])
def string(a):return bytes(u.mem_read(a,16)).split(b'\0')[0].decode()
def fmt(j,v):
 dst=0x80060000
 call(rd(rec(j)+52),raw(j,v) if j<40 else v<<8,dst)
 return string(dst)
for j,v,s in [(0,0,'1'),(0,11,'12'),(1,127,'127'),(2,3,'D'),(3,4,'RAND'),(4,64,'0'),(4,54,'-10'),(4,127,'+100'),(7,2,'AUTO'),(9,1,'0.50'),(10,32,'-32'),(10,65,'+1'),(40,0,'SIN'),(41,9,'PINK')]:
 x=fmt(j,v);assert x==s,(j,v,x,s)
u.mem_write(snd+20+2*27,b'\1\0')
for v,w in [(0,'0.10Hz'),(87,'440Hz'),(127,'20000Hz')]:
 assert fmt(9,v)==w,fmt(9,v)
from op4_filter import frequency
for j in range(44,48):
 for value in range(128):
  assert fmt(j,value)==('OFF' if value==64 else ('LP' if value<64 else 'HP')+str(frequency(value))+'Hz')
print('Headers matched incl 4 x 128 filter positions',flush=True)
seq=0
for j in [40,41,42,43,0,2,3,7,8,16,24,32]:
 slot=extra_slots[j-40] if j>=40 else params[j][0]
 top=127 if j>=44 else 9 if j>=40 else tops[j]
 val=0x4200 if j>=40 else 0
 for direction in (1,-1):
  for k in (range(1,top+1) if direction>0 else range(top-1,-1,-1)):
   u.mem_write(snd+20+2*slot,struct.pack('>H',val))
   seq+=1
   for name,x in [('op_event',seq),('smp_knob_d',direction*12),('smp_knob_code',1+(global_knobs[j] if j<8 else j%8))]:put(sy[name],x&0xffffffff)
   val=call(sy['smp_quant'],snd,slot,0x6400 if direction>0 else 0,oid[j])
   assert val==(0x4200+k if j>=40 else raw(j,k)),(j,val,k)
print('Stepped selectors, both directions, accelerated input OK',flush=True)
v=0x80060000
put(v,v+8,v+8+4*42)
put(v+8,32,*sorted(ids),60)
call(sy['op_sort'],v)
assert [rd(v+12+4*j) for j in range(40)]==[oid[j] for j in global_order]+oid[8:40]
assert all(call(sy['op_group'],r)==1 for r in ids)
print('MOD order',*labels)
u.mem_write(snd+222,b'\0')
call(sy['wr_names'])
assert snap==snapshot(),[j for j in range(48) if snap[j]!=snapshot()[j]]
assert call(sy['op_group'],207)==0
print('Stock restore OK')
# Execute the actual list epilogue with a vector and a simulated caller.
u.mem_write(snd+222,b'\x06')
put(v+8,32,*sorted(ids),60)
put(v+500,v)
put(sp+44,0x80001000)
u.reg_write(UC_M68K_REG_A7,sp)
u.reg_write(UC_M68K_REG_A3,v+500)
u.emu_start(0x4003974a,0x80001000,count=300000)
assert u.reg_read(UC_M68K_REG_D0)==v+500 and u.reg_read(UC_M68K_REG_A7)==sp+48
assert [rd(v+12+4*j) for j in range(40)]==[oid[j] for j in global_order]+oid[8:40]
print('LFO epilogue + stack OK')
# Redrawing the SYN page normally restores the machine's formatters.
call(sy['wr_names'])
# Full framebuffer checks in grid25_test.py
# Run the stock setter and both logical reads after real knob-event metadata.
ps=0x80040000
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
for j in [40,41,42,43,44,45,46,47,0,1,2,3,7,8,16,24,32,4,10]:
 slot=extra_slots[j-40] if j>=40 else params[j][0]
 top=127 if j>=44 else 9 if j>=40 else tops[j]
 u.mem_write(snd+20+2*slot,struct.pack('>H',0x4240 if j>=44 else 0x4200 if j>=40 else raw(j,0)))
 span=top if j>=44 or top<=11 else params[j][3]-params[j][2]
 for sign in [1,-1]:
  for k in (range(1,span+1) if sign>0 else range(span-1,-1,-1)):
   seq+=1
   for name,x in [('op_event',seq),('smp_knob_d',sign),('smp_knob_code',1+(global_knobs[j] if j<8 else j%8))]:put(sy[name],x&0xffffffff)
   call(0x40037b74,ps,oid[j],0x6400 if sign>0 else 0,0,0,1,1)
   val=call(0x4003713c,ps,oid[j])
   wanted=k<<8 if j>=40 else (raw(j,k) if top<=11 else (params[j][2]+k)<<8)
   assert val==wanted,(j,sign,k,val,wanted)
   if j>=40:assert call(0x4003713c,ps,ids[slot-25])==0x4200
   if j==4 and k==60:assert fmt(j,64)=='0'
print('Stock encoder setter round trips incl DTUN, FIN, WAVE OK')
