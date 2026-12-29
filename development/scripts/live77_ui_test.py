from pathlib import Path
import zlib,struct
exec(Path("scripts/op4_coldfire.py").read_text().replace('HW74','HW77'))
dest=Path('../builds/HW77/checks')
sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
for a in [0x42430000,0x44640000,0x44500000,0x40290000]:
 u.mem_write(a,Path('../benchmarks/op4/hw41/%08x.bin'%a).read_bytes())
c=0x80066000
put(c,0,128,64,2,c+32)
guard=b'\xaa'*16
u.mem_write(c+32+1024,guard)
def chunk(n,s):return struct.pack('>I',len(s))+n+s+struct.pack('>I',zlib.crc32(n+s))
def draw(name):
 assert call(sy['live77_draw'],c)==1
 assert u.mem_read(c+32+1024,16)==guard
 z={(x,y) for x in range(128) for y in range(64) if rd(c+32+8*x+4*(y//32))&(1<<(31-y%32))}
 assert 250<len(z)<6800,len(z)
 data=b''.join(b'\0'+bytes(255 if (x//5,63-y//5) in z else 18 for x in range(640)) for y in range(320))
 (dest/(name+'.png')).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',640,320,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))
u.reg_write(UC_M68K_REG_SR,0x2700)
from unicorn import UC_HOOK_CODE
for a in (0x40120270,0x40120276,0x4011c650,0x40120264):u.mem_write(a,bytes.fromhex('70004e75'))
heap=0x80080000
def alloc(uc,pc,length,data):
 global heap
 n=rd(uc.reg_read(UC_M68K_REG_A7)+4)
 assert n<4096,n
 uc.reg_write(UC_M68K_REG_D0,heap)
 heap+=(n+15)&~15
u.mem_write(0x40120264,bytes.fromhex('4e75'))
u.hook_add(UC_HOOK_CODE,alloc,begin=0x40120264,end=0x40120264)
q=0x80062a00
u.mem_write(0x40001928,bytes.fromhex('202f00044e75')) # supply one queued UI item
state=sy['live77']
def event(k,flags,kind=0):
 put(q,kind<<24,k,flags,0)
 assert call(sy['smp_ui_pop'],q)==q
 return u.mem_read(q,1)[0]==255
def key(k,flags=0):
 a=event(k,flags|1)
 assert a==event(k,flags|16),k
 return a
def turn(k,d):return event(k,(d&255)<<24,1)
def val(k):return struct.unpack('>i',u.mem_read(state+20+4*(k-1),4))[0]
def func(down):
 assert not event(17,int(down))
 assert rd(sy['smp_func_held'])==int(down)
def openclose():
 func(1);assert key(49,2);func(0)
assert not key(49) and not turn(1,1)
openclose()
assert rd(state)==1 and rd(state+4)==65535
assert not key(20) and not key(21)
draw('perform')
for k in range(1,9):
 assert turn(k,35)
 assert val(k)==(0 if k in (3,8) else 63 if k in (1,4) else 127),(k,val(k))
 assert turn(k,-64)
 assert val(k)==(-63 if k in (1,4) else 0)
 func(1);turn(k,1);func(0);assert val(k)==0
assert key(15) and rd(state)==2
assert key(12) and rd(state+4)==0
for k in range(25,41):
 assert event(k,1) and event(k,9) and event(k,16)
 assert rd(state+4)==(1<<(k-24))-1
assert key(10,2) and rd(state+4)==0
for k in [0,2,5,7,9,10,14]:assert key(25+k)
draw('tracks')
assert key(10) and rd(state+4)==65535
assert key(12) and key(27) and rd(state+4)==4
assert key(49) and rd(state)==1
assert not key(25)
for k in (1,2,4,5,6,7):turn(k,8)
draw('active')
# Turn each of 16 hardware voices into a different owner. Voices 3/7
# both belong to logical T3, physical voice 2 belongs to T9.
F=0x80005e60
def hw(a,x):u.mem_write(a,struct.pack('>H',x))
def cell(i,s):return F+168+146*i+2*s
def voice(i,s):return rd(cell(i,s))>>16
def frame():
 for i in range(16):
  for j,v in [(82,32),(83,55),(85,78),(86,12),(87,27),(88,56),(90,110)]:hw(cell(i,j),v<<8)
 call(env['env_tick'])
def msg(ping=0):
 hw(0x8000686a,ping)
 call(env['transport77'])
 return rd(0x8000686a)>>16
put(0x42c5a918,1);hw(F+216,14400)
for i in range(16):
 put(0x800052a8+i*4,kit+52)
 put(0x80005308+i*4,2 if i in (3,7) else 8)
u.mem_write(kit+52+222,b'\x08')
hw(kit+18800,43<<8)
orig=bytes(u.mem_read(kit,19000))
packets=[]
for b in range(8):
 frame();r=msg(256)
 packets.append(r)
 for i in range(16):
  for j,v in [(83,55),(85,78),(86,12),(87,27),(88,56),(90,110)]:
   assert (voice(i,j)!=v<<8)==(i in (3,7) and j!=88),(i,j,voice(i,j))
 assert r&256
print('packets',[hex(r) for r in packets])
assert [r>>12 for r in packets[1::2]]==[1,2,3,5]
assert [r&0xeff for r in packets[1::2]]==[0x800+112,0x800+112,112,112]
assert all(r==0xe12b for r in packets[::2]),packets
assert key(10) and key(12) and rd(state+4)==0
frame()
assert all(voice(i,90)==110<<8 for i in range(16))
assert msg()==0xe02b
assert key(49) and key(12) and not any(val(i) for i in range(1,9))
frame()
assert msg()==0x442b
assert bytes(u.mem_read(kit,19000))==orig
assert turn(5,60)
openclose()
assert rd(state)==val(5)==0 and not key(49)
assert msg()==0x442b
for k in range(128):
 hw(kit+18800,k<<8)
 for ping in [0,256]:
  assert msg(ping)==(ping|(0x4400|k if k else 0))
assert msg(0x401)==0x401
print('UI, controller ownership, frame, zero mask, untouched kit and legacy DIFF OK')

# Entire quarter-note periods and live movement. The previous tests used
# sparse owners. Exercise the full 16 voices and all controls at once.
openclose()
assert key(10) and key(10) and key(49)
assert turn(2,30)
def beat(bpm):
 put(0x42c5a918,0)
 hw(F+216,bpm*120)
 for i in range(6):frame()
 assert voice(0,90)==110<<8
 put(0x42c5a918,1)
 series=[]
 for j in range(90000//bpm+9):
  hw(cell(0,90),110<<8)
  call(env['env_tick'])
  series.append(voice(0,90))
 drops=[i for i in range(1,len(series)) if series[i-1]==110<<8 and series[i]<series[i-1]]
 assert drops==[(90000+bpm-1)//bpm],(bpm,drops)
 assert min(series)<6000 and max(series)==110*256
 print(bpm,'BPM',drops[0],'blocks',min(series),max(series))
for tempo in [120,140]:beat(tempo)
assert key(12)
for k in (1,2,4,5,6,7):assert turn(k,42)
for i in range(32):frame()
for i in range(16):
 assert 110*256<voice(i,86)<=32512 and 110*256<voice(i,87)<=32512
 assert voice(i,88)==56<<8 and voice(i,83)>55<<8 and voice(i,85)>78<<8
assert turn(4,-42)
frame()
assert all(voice(i,83)<55<<8 and voice(i,85)<78<<8 for i in range(16))
assert key(12)
for i in range(36):frame()
assert all(voice(i,86)==12<<8 and voice(i,87)==27<<8 and voice(i,90)==110<<8 for i in range(16))
assert turn(5,45) and key(2)==False
assert rd(state)==0 and val(5)==0 and not turn(5,1)
print('Clock, send recovery, both TAIL directions and page exit OK')
