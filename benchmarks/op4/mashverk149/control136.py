"""Check follower scaling, note detector, busy handover and bus ownership
in the packaged ColdFire firmware. TX and the sequencer are synthetic."""
from live136 import *
import struct
print('Control simulation')
setup136();tables()
def step(busy=0,tick=True):
 u.mem_write(FR136,bytes(2688))
 if tick:put(SH,rd(SH)+1,busy)
 for i in range(16):
  half(FR136+148+i*2,18);half(FR136+2650+i*2,i)
  half(FR136+168+i*146+2*90,64<<8)
 call(env['env_tick'])
 f=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
 return f
def pair(f):
 return set(np.where(f[74:90]==19)[0].tolist())
def source(t,s):half(snd(t)+20+2*32,s<<11)
def visit():call(rcv['twin_poll'],0)
def machine(t,m):u.mem_write(snd(t)+222,bytes([m]))
def trigger():return int(rd(SH+52))
def status():return int(rd(SH+56))
poll(False)
assert trigger()==0 and status()==2
poll(True)
assert trigger()==2
half(pat+122196,8);visit()
assert trigger()==0 and status()==2
u.mem_write(pat+122201,bytes([1]))
half(pat+1701+1164,12);visit()
assert trigger()==2
half(pat+1701+1164,7);visit()
assert trigger()==0 and status()==2
u.mem_write(pat+122201,bytes([0]));poll(False)
print('PASS headless step, note, deleted note, master and per track length')
for i in range(16):put(0x80005220+4*i,0);put(0x800052a8+4*i,snd(i))
a=step()
assert len(pair(a))==2 and a[22]==1
source(1,1);a=step()
assert len(pair(a))==0 and a[22]==0
source(1,2)
machine(2,4);a=step()
assert len(pair(a))==0 and a[22]==0
machine(2,19);source(2,1);visit();a=step()
assert len(pair(a))==0 and a[22]==0
source(1,0);source(2,5);a=step()
assert len(pair(a))==4 and a[22]==33
assert sorted(a[1325+i] for i in pair(a))==[1,1,2,2]
put(0x80005218,2);a=step()
assert all((a[58+i]==0)==bool(a[1325+i]==1) for i in pair(a))
put(0x80005218,0,2);a=step()
assert all((a[58+i]==0)==bool(a[1325+i]==2) for i in pair(a))
put(0x80005218,0,0)
for j in range(35):a=step(tick=False)
assert not pair(a) and a[22]==0
a=step();assert len(pair(a))==4
machine(2,18);visit()
for k in range(16):put(0x80005220+4*k,int(k>=2))
a=step()
assert pair(a)=={0,1}
put(0x80005220+4,1);a=step()
assert not pair(a) and a[22]==0
for k in range(16):put(0x80005220+4*k,0)
a=step();assert len(pair(a))==2 and a[22]==1
print('PASS self, MIDI, cycle, two independent BUS tracks, mute/solo, stale telemetry, priority handover and recovery')
machine(1,18);visit();step()
base=64<<8
for i in range(16):
 call(env['select97'],snd(i),0,5)
 for k,v in [(101,0),(102,0),(103,63),(104,90),(105,0),(106,0),(107,i+1),(108,32 if i%2==0 else 96)]:val(i,k,v)
def level(t,z):half(SH+8+2*t,z)
def amps():
 a=step()
 return [int(a[84+73*i+90]) for i in range(16)]
for t in range(16):
 level(t,8000)
 a=amps()
 assert a==[base+(4000 if t%2 else -4000) if j==t else base for j in range(16)],(t,a)
 level(t,0);assert amps()==[base]*16
val(0,102,4);level(0,8000)
assert amps()[0]==base-4000
level(0,0);assert [amps()[0] for _ in range(13)]==[base-4000]*12+[base]
val(0,102,0);val(0,101,12);val(0,105,15)
level(0,8000);attack=[amps()[0] for _ in range(60)]
level(0,0);release=[amps()[0] for _ in range(60)]
assert base>attack[0]>attack[-1]>=base-4000 and sorted(attack,reverse=True)==attack
assert release[0]<release[-1]<=base and sorted(release)==release
print('PASS T1..T16 isolated, both signs, HOLD=4 holds 12 blocks, attack and release monotonic')
