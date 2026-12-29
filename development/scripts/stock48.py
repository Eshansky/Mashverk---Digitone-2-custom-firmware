"""Compare stock SYN page records, panel driver and setter output with unmodified 1.11."""
from op4_coldfire import *
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
for a in [0x42430000,0x44640000,0x44500000,0x40290000]:
 u.mem_write(a,Path('../benchmarks/op4/hw41/%08x.bin'%a).read_bytes())
u.mem_write(0x42431a6c,b'\0')
snd=kit+52
ps=0x80040000
put(ps,ps+256);put(ps+256+80,0x40036720);put(ps+16,ps+512)
put(ps+512,ps+768);put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',snd)+b'\x4e\x75')
put(ps+768+16,ps+1200);u.mem_write(ps+1200,bytes.fromhex('4e75'));put(ps+4,ps+512)
stock=platform.split(load(Path('../firmware/cache/dn2.syx').read_bytes()).container.find(3).unpack())[0]
assert main[0x11f82c:0x11fa2c]==stock[0x11f82c:0x11fa2c]
def test(custom):
 result={}
 for t,num in enumerate([4,3,4,1]):
  if custom:
   u.mem_write(snd+222,b'\x06');call(sy['wr_names'])
  u.mem_write(snd+222,bytes([t]))
  if custom:call(sy['wr_names'])
  assert call(0x400c24d2,t)==num
  for k in range(num):
   p=call(0x400c24ee,t,k)
   for i in range(8):
    rec=rd(p+8+i*4)
    if not rec:continue
    for func in (0,1):
     if custom:put(sy['smp_func_held'],func)
     for d in (-127,-8,-1,1,8,127):
      if custom:
       for name,v in [('op_event',len(result)+1),('smp_knob_d',d),('smp_knob_code',i+1),('smp_knob_at',rd(0x4058E8D4))]:put(sy[name],v&0xffffffff)
      proposed=16384+128*d
      call(0x40037b74,ps,rec,proposed,0,0,1,1)
      result[t,k,i,rec,func,d]=call(0x4003713c,ps,rec)
 return result
a=test(True)
print("distinct readbacks",len(set(a.values())),"moving controls",sum(len({v for k,v in a.items() if k[:4]==ctrl})>1 for ctrl in {k[:4] for k in a}))
u.mem_write(0x40000400,stock);u.ctl_remove_cache(0x40000400,0x40000400+len(stock))
b=test(False)
assert a==b,[(k,v,b.get(k)) for k,v in a.items() if v!=b.get(k)][:5]
print(len(a)//12,'stock controls,',len(a),'setter comparisons PASS')
