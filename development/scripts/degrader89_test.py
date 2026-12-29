"""Exercise actual SHARC packets and audio blocks, including the ring seam."""
from lab89 import *
import degrader89 as dg
assert z.N==65536
def pair(length,repeat=1,arm=1,cut=0,brk=0):
 packet(0x6100|(length&255))
 packet(0x8000|((brk&63)<<9)|((brk&64)<<1)|37)
 packet(0x7100|(length>>8)|(repeat<<11)|(arm<<10)|(cut<<9))
 assert get(dg.TTL)==6 and get(z.BRAKE)==brk
 assert get(df.CTRL)==37 and get(dg.REQUEST)==(length*4 if repeat else 0)
counts=[]
def play(i,signal=True):
 for ch in range(2):
  for j in range(32):
   x=(((i*32+j)*(29+ch*78)+71+ch)%4096-2048)/4096 if signal else (0.25 if ch else -0.5)
   fput(z.MIX_BUF+128*ch+4*j,x)
 counts.append(main())
 a=[[fget(z.MIX_BUF+128*ch+4*j) for j in range(32)] for ch in range(2)]
 assert all(math.isfinite(x) and abs(x)<=.501 for t in a for x in t)
 assert not(get(z.WET) and get(dg.WET))
 return a
def off():
 for j in range(10):a=play(j,False)
 assert a==[[-.5]*32,[.25]*32]
 for addr in [dg.HEAD,dg.HISTORY,dg.WET,dg.ENABLE,dg.OPEN,dg.TTL]:
  assert not get(addr),(hex(addr),get(addr))
packet(0x6101);packet(0);packet(0);packet(0x7fff)
assert not get(dg.ENABLE)
for i in range(12):
 packet((0x6100,0x8100|37,0x7300,0x8100|37)[i%4])
 a=play(i,False)
 for t,x in zip(a,[-.5,.25]):
  assert t==[x*(1-min(64,max(0,(i-2)*32+j+1))/64) for j in range(32)]
 assert not get(dg.HISTORY)
off()
print('DROP 64-sample ramp, stale packets, loss timeout PASS')
for L in (225,643,750):
 pair(L)
 put(dg.HEAD,4*(z.N-64))
 seq=[[],[]]
 for i in range((L*3+255)//32):
  if i and i%4==0:pair(L)
  a=play(i)
  for ch in range(2):seq[ch]+=a[ch]
  if 32*i<L:assert not get(dg.WET)
  if 32*i>=L+32:assert fget(dg.WET)==1
 start=((L+31)//32)*32
 for y in seq:
  assert y[start+64:]==y[start+64-L:-L],L
  assert len(set(y[start:start+L]))>L//2
 assert seq[0]!=seq[1]
 pair(L,cut=1)
 play(0);assert all(ch[-1]==0 for ch in play(1))
 pair(L);play(2);play(3)
 assert play(4)==[[y[len(y)-L+128:len(y)-L+160] for y in seq][ch] for ch in range(2)]
 pair(L+1);play(0);play(1);assert not get(dg.WET)
 play(2);play(3);assert fget(dg.WET)==1 and get(dg.DELAY)==4*(L+1)
 print('Stereo period',L,'samples, ring wrap, DROP + FREZ, retiming PASS')
 if L==225:
  for i in range(6):
   packet(0xfe80);play(i)
  assert fget(z.WET)==1 and not get(dg.WET)
  for i in range(45):
   if i%4==0:pair(L)
   play(i)
  assert fget(dg.WET)==1 and not get(z.WET)
  print('FREZ -> BRK -> FREZ PASS')
 off()
print(len(counts),'blocks. Worst observed instruction count (not cycles)',max(counts))
