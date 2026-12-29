"""Regression via actual keys on the automatically resumed OS. All data is emulator RAM."""
from pathlib import Path
import os
here=Path(__file__).resolve().parent
src=(here/'live133.py').read_text().split('mask=0x405c5600')[0].replace('count=500000','count=4500000').replace('==0x40000410\n','==0x40000410,hex(u.reg_read(K.UC_M68K_REG_PC))\n')
exec(src)
ui=json.loads((p/'cf/hw41/symbols.json').read_text())
ev=0x405c5600
def key(v,flags=1,expected=1):
 for flag in (flags,16):
  u.mem_write(ev,struct.pack('>III',0,v,flag))
  try:ret=call(ui['live77_event'],ev,v)
  except:
   pc=u.reg_read(K.UC_M68K_REG_PC)
   print('fault on',v,flag,hex(pc),bytes(u.mem_read(pc-4,16)).hex());raise
  assert ret==expected,(v,flag,ret)
def mode():return read(ui['seq139'])
def err():return read(ui['seq139']+24)
def run(n):
 key(54,3)
 assert mode()==2
 for _ in range(n):key(14)
 assert read(ui['seq139']+20)==n
 key(10)
 assert not err() and mode()==0,(err(),mode(),n)
def mem(a,n):return bytes(u.mem_read(a,n))
def w(a,v,n=1):u.mem_write(a,int(v).to_bytes(n,'big'))
def pat():return mem(seq,122478)
def step(i):return seq+2*i
def fl(i):return read(step(i),2)
def head(i):return read(seq+76368+2*i,2)
def note(index):return seq+27216+index*6
def chain(i):
 n=head(i);out=[]
 while n!=65535:
  assert n<8192 and len(out)<16
  a=note(n);assert mem(a,2)==bytes([0,i]),(i,n,mem(a,6))
  out.append(mem(a+2,4))
  n=read(seq+80464+n*2,2)
 return out
def mark(i):
 return (fl(i)&~16,tuple(chain(i)),tuple(read(seq+j+i,1) for j in range(256,1152,128)),read(seq+120128+i,1),tuple(call(0x4003cdba,model,0,i,k)&65535 for k in [35,43,90]))
def fixture():
 for k in range(128):
  w(step(k),16*(k&1),2)
  w(seq+76368+2*k,65535,2)
  w(seq+120128+k,0)
 for i,n in enumerate([0,3,10,15,63,127]):
  w(step(n),0x381|(16*(n&1)),2)
  w(seq+76368+2*n,i,2)
  w(seq+80464+2*i,65535,2)
  u.mem_write(note(i),bytes([0,n,60+i,33+i,14+i,i]))
  for k in range(256,1152,128):w(seq+k+n,5+i)
 w(step(6),0x7801,2)
 w(seq+80464+2,6,2)
 w(seq+80464+12,7,2)
 w(seq+80464+14,65535,2)
 u.mem_write(note(6),bytes([0,3,64,87,19,1,0,3,72,75,15,1]))
 w(seq+96851,0)
 for i,k in [(0,35),(3,43),(6,90),(10,35),(10,90),(15,43),(127,35)]:
  assert call(0x4003ceee,model,0,i,k,(70+i%30)<<8)&255
 assert call(0x4003ceee,model,1,3,35,33<<8)&255
print('Active',hex(ctx),read(0x42431a6c,1),hex(read(ctx+16)))
initial=pat()
key(52,3);key(11);key(13);key(12);assert pat()==initial and mode()==0
for keys,amount in [([15]*5,36),([13]*8,-36),([15,15,15,14],-1),([11],0)]:
 key(52,3)
 assert mode()==1
 for k in keys:key(k)
 key(10)
 assert read(seq+1156,1)==amount&255 and mode()==0
assert pat()==initial
print('PASS native transpose -36..+36, octave, single, NO, no pitch edits')
fixture()
save=pat()
w(seq+122196,16,2)
before=pat()
key(54,3);key(14);key(12)
assert before==pat()
a=[mark(i) for i in range(16)]
run(1)
assert [mark(i) for i in range(16)]==a[::-1]
assert all(fl(i)&16==16*(i&1) for i in range(128))
assert call(0x4003cdba,model,1,3,35)&65535==33<<8
run(1)
assert pat()==before
run(0)
assert sorted(mark(i) for i in range(16))==sorted(a)
assert [mark(i) for i in range(16)]!=a
print('PASS placement shuffle + reverse, trigless locks, three-note chord, step fields, swing and second track')
u.mem_write(seq,save)
before=pat()
run(1)
assert [head(j)for j in (0,64,112,117,124,127)]==[5,4,3,2,1,0]
assert read(seq+120128+117,1)==2 and read(seq+120128+10,1)==0
run(1)
assert pat()==before
w(seq+122201,1);w(seq+1164,16,2)
w(seq+122176+33,6)
w(seq+1170,0);w(seq+1172,2)
major=mem(0x4020ec20,13)
before=pat()
for op in range(2,9):
 u.mem_write(seq,before)
 run(op)
 b=pat()
 hits=[j for j,(old,new)in enumerate(zip(before,b)) if old!=new]
 field={2:2,3:4,4:5}.get(op,3)
 assert hits and all((j-27216)%6==field and (j-27216)//6 in [0,1,2,3,6,7] for j in hits),hits[:25]
 vals=[[n[field-2] for n in chain(i)]for i in (0,3,10,15)]
 print('op',op,vals)
 if op==2:assert all(major[(v-2)%12] for chord in vals for v in chord)
 if op==3:assert all(2<=v<=78 for chord in vals for v in chord)
 if op==4:assert all(min(v,256-v)<=23 for chord in vals for v in chord)
 if op>=5:assert all(len(set(x))==1 for x in vals)
 if op in (6,7):assert [x[0] for x in vals]==[1,43,85,127][::1 if op==6 else -1]
 if op==8:assert all(v==255 for chord in vals for v in chord)
print('PASS 9 actions, individual track length, velocity unlock, untouched out-of-range notes')
u.mem_write(seq,before);w(seq+80464,0,2)
damaged=pat();key(54,3);key(14);key(10)
assert mode()==2 and err()==2 and pat()==damaged
key(12)
u.mem_write(seq,before)
key(54,3);w(0x42431a6c,1);key(10)
assert not mode() and pat()==before
w(0x42431a6c,0)
print('PASS invalid chain + track changes fail closed')

u.mem_write(seq,initial)
w(seq+122196,16,2)
run(0)
positions=[j for j in range(128) if fl(j)&1]
print('new steps',positions)
assert len(positions)==4 and max(positions)<16
assert all(len(chain(j))==1 for j in positions)
print('PASS initial placement through OS note allocator')
