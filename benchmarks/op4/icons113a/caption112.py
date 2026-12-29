from names import *
import names
from unicorn import UC_HOOK_CODE
from unicorn.m68k_const import UC_M68K_REG_A7
print('Image',hashlib.sha256(file.read_bytes()).hexdigest())
clock=0x4058e8d4
native=sy['line111']
lines=[]
def trace(m,pc,size,data):
 a=m.reg_read(UC_M68K_REG_A7)
 xx,yy,addr,n,w=[rd(a+v)for v in (8,12,16,20,24)]
 assert 43<=xx<=98 and yy in [12,17,20,39,44,47] and 0<n<=28 and w==56,(xx,yy,n,w)
 lines.append((xx,yy,bytes(m.mem_read(addr,n))))
u.hook_add(UC_HOOK_CODE,trace,begin=native,end=native)
def show(t):
 put(clock,t&0xffffffff)
 lines.clear()
 return render()
put(sy['smp_knob_code'],0)
a='HH Closed 1984';b='PC Naturell Cow'
slot(24,a);slot(34,b)
words[oid[1]]=87<<8;words[oid[5]]=30<<8
frame=show(992)
assert [(yy,s) for x,yy,s in lines]==[(44,a.encode()),(17,b.encode())],lines
assert frame==show(999992)
for row,d in [(27,1),(0,-1)]:
 shaft={(x,row+5)for x in range(77,92)}
 head={(84+d*(7-k),row+5+e*k)for e in(-1,1)for k in range(1,4)}
 inside={(x,j)for x,j in frame if 76<=x<=92 and row<=j<row+10}
 assert inside==shaft|head
print('Recreated the names of 24 and 34. Stable single lines. Measured both 1-pixel arrows PASS')
def crop(f):
 return {(x,k)for x,k in f if k<27}
k=0;examples=[]
for text in ['Midnight Tape Snare v2','909_Closed_Hat_Acoustic_Layer_37_b','PC_---_Cow_24___-abcdefghij------.zyxwvutsrqpon_2','123456789012345678901234567890123456789012345678901234567890123',
 'Верхний Ледяной Колокол Купол 24','@' * 63,'-#_'*21]:
 assert len(text.encode())<=63 or text.startswith('Верхний')
 slot(24,text)
 scratch=0x80065500
 length=call(sy['name110'],24,scratch)
 actual=bytes(u.mem_read(scratch,length)).replace(b' ',b'')
 t=0xfffffafd
 data=b''
 for j in range(7):
  f=show(t+j*2304)
  assert crop(f)==crop(frame)
  keys=[s for x,yy,s in lines if yy>26]
  if text.startswith('909') and j<2:examples.append(f)
  if text.startswith('Mid'):assert keys==[b'Midnight Tape',b'Snare v2'],keys
  data+=b''.join(keys).replace(b' ',b'')
  assert actual.startswith(data),(text,keys,data)
  assert show(t+j*2304+2303)==f
  if data==actual:break
 assert data==actual,(text,data,actual)
 show(t+(j+1)*2304)
 assert actual.startswith(b''.join(s for x,yy,s in lines if yy>26).replace(b' ',b''))
 k+=1
print('7 wrap cases incl. max byte and widest glyphs. All content shown. Other row fixed. Timer rollover PASS')
png('continuation',examples,2,4)
for idx in [1,5]:
 slot(24,a)
 names.locked=[oid[idx]]
 assert len(frame^show(7000))==58*26
names.locked=[]
names.page=1
setup=show(0);assert not lines
assert setup==show(99999)
names.page=0;assert frame==show(100001)
print('Two independent p-lock areas, caption poll off on SETUP, return to SAMPLES PASS')
