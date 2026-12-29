from op4_coldfire import *
assert call(0x400c24d2,6)==6
for page in range(6):
 desc=call(0x400c24ee,6,page)
 records=[rd(desc+8+4*j) for j in range(8)]
 assert records==([v[1] for v in params]+extra_ids)[page*8:page*8+8],records
 print(bytes(u.mem_read(rd(desc),12)).split(b'\0')[0],records)
mask_addr=rd(0x40039572)
for mask in (0x1e00,0xe00,0x600):
 dest=[]
 for slot in range(25,65):
  rec=call(0x400dc02a,slot,6,0)
  assert rec==ids[slot-25],(slot,rec)
  assert rd(0x401f7f94+60*rec+4)==slot
  if call(mask_addr,rec)&mask==mask:dest.append(rec)
 print(hex(mask),len(dest))
 assert dest==ids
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
 for dest in range(25,65):
  u.mem_write(0x4463ed18,bytes(0x1800))
  u.mem_write(buf,bytes(4096))
  u.mem_write(buf+34+2*dest,b'\x40\0')
  u.mem_write(buf+36+16*j,struct.pack('>8H',0x7000,0x100,0x4000,dest<<8,0x100,0,0,0x5000))
  call(0x40137726,buf,0x10000,65535,65535,0x80030000,0x80030100,0)
  if u.mem_read(buf+34+2*dest,2)!=b'\x40\0':changed.append(dest)
 print('Changed',j+1,len(changed))
 assert len(changed)==40
from op4_layout import raw
out=Path('../benchmarks/op4')
v=bytearray((out/'mac.bin').read_bytes())
v[0]=7
u.mem_write(buf,bytes(4096))
u.mem_write(0x4463ed18,bytes(0x1800))
for i,(slot,*_) in enumerate(params):
 u.mem_write(buf+34+2*slot,struct.pack('>H',raw(i,v[i])))
for j in range(3):
 u.mem_write(buf+36+16*j,struct.pack('>8H',0x7000,0x100,0x4000,params[11+j*8][0]<<8,0x100,0,0,0x5000))
call(0x40137726,buf,0x10000,65535,65535,0x80030000,0x80030100,0)
for i in [11,19,27]:
 x=int.from_bytes(u.mem_read(buf+34+2*params[i][0],2),'big')>>8
 print(i,v[i],x)
 assert x!=v[i] and x<=127
 v[i]=x
(out/'mod.bin').write_bytes(v)
# Execute firmware's destination enumeration loop. Substitute only the view's
# sound accessor and the vector push, with a scratch vector in emulated RAM.
ps=0x80040000
put(ps,ps+256)
put(ps+256+80,0x40036720)
put(ps+16,ps+512)
put(ps+512,ps+768)
put(ps+768+40,ps+1024)
u.mem_write(ps+1024,b'\x20\x3c'+struct.pack('>I',kit+52)+b'\x4e\x75')
for s,r in enumerate(ids,25):
 assert call(0x40036720,ps,s)==r
 z=call(0x40036bfa,ps,r);assert z&255==1,(s,r,hex(z))
assert call(0x40036bfa,ps,244)==0
for mask in (0x1e00,0xe00,0x600):
 put(sp+52,mask)
 put(ps+1100,ps+1200)
 for reg,value in [(UC_M68K_REG_D2,25),(UC_M68K_REG_A5,ps),(UC_M68K_REG_A2,mask_addr),(UC_M68K_REG_A3,ps+1100),(UC_M68K_REG_A4,ps+1150),(UC_M68K_REG_A7,sp)]:
  u.reg_write(reg,value)
 # a0 = argument 2, d0 = *a0, (a6)+ = d0
 u.mem_write(ps+1150,bytes.fromhex('206f000820102cc04e75'))
 u.reg_write(UC_M68K_REG_A6,ps+1200)
 u.emu_start(0x4003958a,0x400395b6,count=2000)
 for i in range(39):u.emu_start(0x400395b6,0x400395b6+2,count=1);u.emu_start(0x400395b8,0x400395b6,count=2000)
 assert u.reg_read(UC_M68K_REG_A6)==ps+1360
 assert [rd(ps+1200+i*4) for i in range(40)]==ids
 print('DEST loop',hex(mask),'40 OK')
# Stock ParameterSet getter and setter on a mock sound. Use the event
# notification path and a no-op observer, with no sequencer running.
put(ps+768+16,ps+1200)
u.mem_write(ps+1200,bytes.fromhex('4e75'))
put(ps+4,ps+512)
def write(r,v):call(0x40037b74,ps,r,v<<8,0,0,1,1)
def read(r):return call(0x4003713c,ps,r)
for k,(slot,alias) in enumerate(zip(extra_slots,extra_ids)):
 assert rd(0x401f7f94+60*alias+4)==slot
 assert call(0x40036bfa,ps,alias)&255==1
 assert call(mask_addr,alias)==0
 rid=ids[slot-25]
 for x in (4,63,124):
  write(rid,x)
  for v in range(10 if k<4 else 128):
   write(alias,v)
   assert read(alias)==v<<8 and read(rid)==x<<8,(k,x,v,read(alias),read(rid))
   assert call(0x40037208,ps,alias)==v<<8
  write(rid,55)
  assert read(alias)==v<<8
 print('independent',alias,rid)
# Test the installed LFO wrapper with all physical voices mapped to an OP4 sound.
mirror=0x800068e4
for b in range(16):
 put(0x800052a8+4*b,kit+52)
 u.mem_write(mirror+34+202*b,bytes(202))
 for j in range(3):
  u.mem_write(mirror+36+202*b+16*j,struct.pack('>8H',0x7000,0x100,0x4000,extra_slots[j]<<8,0x100,0,0,0x5000))
 for slot in extra_slots:
  u.mem_write(mirror+34+202*b+slot*2,bytes([64,123]))
call(rd(0x400272d6),mirror,0x10000,65535,65535,0x80030000,0x80030100,0)
for b in range(16):
 for k,slot in enumerate(extra_slots):
  hi,lo=u.mem_read(mirror+34+202*b+slot*2,2)
  assert lo==(9 if k<4 else 63),(b,k,hi,lo)
  if k>=3:assert hi==64
print('LFO isolation OK')
# Copy the real words produced by the setter and post-LFO hook for a DSP test.
from op4_layout import raw
probe=bytearray((out/'mac.bin').read_bytes())
probe[0]=7;probe[3]=0;probe[7]=0
probe[40:48]=bytes([2,4,0,9,32,55,64,127])
for i in range(4):probe[11+i*8]=127 if i==0 else 0
for i,(_,rid,*_) in enumerate(params):write(rid,raw(i,probe[i])>>8)
for k,rid in enumerate(extra_ids):write(rid,probe[40+k])
u.mem_write(mirror+34,bytes(202))
for slot in range(25,65):
 u.mem_write(mirror+34+2*slot,bytes(u.mem_read(kit+52+20+2*slot,2)))
call(rd(0x400272d6),mirror,0x10000,65535,65535,0x80030000,0x80030100,0)
words=u.mem_read(mirror+34+50,80)
(out/'shape-frame.bin').write_bytes(words)
(out/'shape-probe.bin').write_bytes(probe)
# Stock FM track still sees the unmodified word.
u.mem_write(kit+52+222,b'\0')
write(205,81)
assert read(205)==81<<8
print('stock FM read/write OK')
