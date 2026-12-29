from chip_test import *
def verify(speed,mode,direction=0,dest=0):
 v=w.defaults.copy()
 v[20]=127;v[21]=direction;v[28:31]=[dest,speed,mode]
 rows=[]
 def capture(st):
  a=dsp.MNM_RENDER_DM
  def f(k):return struct.unpack('<f',struct.pack('<I',word(st,a+4*k)))[0]
  arp,macro=[word(st,a+4*k) for k in (52,53)]
  assert 0<=arp<=3 and 0<=macro<=3
  assert math.isfinite(f(37)) and 0<f(37)<=.481
  rows.append((arp,macro))
  # Advance through all positions without simulating the intervening audio.
  i=len(rows)
  poke(st,a+512+4*6,live.bits((i%4)*.25))
  poke(st,a+512+4*7,i//4)
 n=25 if speed!=0 else 49
 x,t=play(mem,v,n,capture=capture)
 for i,(arp,macro) in enumerate(rows):
  a=i//4;k=int(i*.25*2**(speed-2))
  if direction<3:assert arp==[a%4,(-a)%4,[0,1,2,3,2,1][a%6]][direction],(i,arp)
  if mode<3:assert macro==[k%4,min(k,3),[0,1,2,3,2,1][k%6]][mode],(i,macro,k)
 print('OK',speed,mode,direction,dest,rows[:9],max(t),flush=True)
if __name__=='__main__':
 v=w.defaults.copy()
 assert not any(play(mem,v,2,trigs=())[0])
 v[20]=127;rows=[]
 def capture(st):rows.append(tuple(word(st,dsp.MNM_RENDER_DM+4*k) for k in (52,53)))
 x,t=play(mem,v,66,trigs=(0,64),capture=capture)
 assert all(i==j for i,j in rows) and set(rows)=={(j,j) for j in range(4)} and rows[64]==(0,0),rows
 print('silent before trigger, 96 Hz ARP and macro locked, retrigger OK',flush=True)
 for j in range(5):verify(j,j%4,j%4,j)
 for patch in ([0]*32,w.top):
  x,t=play(mem,patch,3)
  print('peak',max(map(abs,x)))
