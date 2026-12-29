from lanes146 import *
def raw(t,j,k):return ([2,3,4,6,7,8][(t+j)%6]<<8)|((t*11+j*5+7*k)%128)
for group in [0,8]:
 clear(tab);use(tab)
 for t in range(group,group+8):
  for j in range(128):
   for k in range(8):assert setlane(t,j,2+k,raw(t,j,k))
  assert setlane(t,31,0,0x100) and setlane(t,31,1,0x200)
 before=dump(tab,sz)
 print('heads', [before[i*258:i*258+2].hex() for i in range(10)])
 assert not setlane((group+8)%16,2,2,0x200)
 assert not write((group+8)%16,0,67,0x1800)
 assert dump(tab,sz)==before
 save()
 print('stored', [dump(tmp+i*258,2).hex() for i in range(10)])
 assert dump(back,20640)==before[:20640]
 for t in range(group,group+8):
  for j in range(128):
   want=[raw(t,j,k) for k in range(8)]
   assert not locklist(t,j)
   assert rd(lst+1600)==(0x534c0000|t<<8|j)
   assert rd(lst+1612)==255
   assert [get16(lst+1616+2*k) for k in range(8)]==want
   assert [getlane(t,j,k) for k in range(2)]==([0x100,0x200] if j==31 else [65535,65535])
   assert rd(lst+1604)==(0x1000200 if j==31 else 0xffffffff)
 print(group,'..',group+7,'all 128 steps, sliders, saturation, persisted bytes, playback list PASS')
clear(tab);use(tab)
for t in range(16):
 for j in [0,1,63,127]:
  assert setlane(t,j,9,0x280-1) and write(t,j,67,0x4400)
save()
for t in range(16):
 for j in [0,1,63,127]:
  assert dict(locklist(t,j))=={67:0x4400} and rd(lst+1612)==128 and get16(lst+1630)==0x27f
  call(0x4003d14e,M,t,j)
  assert not locklist(t,j) and rd(lst+1612)==0 and getlane(t,j,9)==65535
print('Normal locks coexist with tagged values, clear releases all lanes PASS')
ctx=0x41400000;vec=ctx+256;b=vec+32
put(ctx+44,M);put(ctx+60,0);put(vec+4,b,b+72);put(b+48,b+72,b+72)
for k in range(8):assert setlane(0,127,k+2,raw(0,127,k),back)
call(sym['sl_tcopy'],0,ctx,127);put(ctx+60,15);call(sym['sl_tpaste'],0,ctx,0,vec)
assert [getlane(15,0,k+2) for k in range(8)]==[raw(0,127,k) for k in range(8)]
print('Trig clipboard without slide locks, track 1 step 128 to track 16 step 1 PASS')
