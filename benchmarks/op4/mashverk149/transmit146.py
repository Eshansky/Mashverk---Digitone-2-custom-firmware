from lanes146 import *
from live105 import initialize,transmit,half,r16,val
order=[0,2,3,6,1,5,4,7];pulse=[111,113,112,116,115,0,0,109]
def targets(m):
 if m==0:return {j:(k,[38,53,75,112,1,0,0,6][j]) for j,k in enumerate(pulse) if k}
 if m==1:return {0:(117,25),1:(118,1),3:(119,90)}
 return {j:(120+(order[j] if m==8 else j),1 if ((m==7 and j==4) or (m==3 and j in (4,5))) else 17+13*j) for j in range(8)}
def putfx(t,m,step=3):
 for j,(slot,n) in targets(m).items():assert setlane(t,step,j+2,(m<<8)|n)
def applyfx(t,step=3,pre=True,voice=None):
 v=t if voice is None else voice
 if pre:call(sym['sl_pre'],v,t)
 assert locklist(t,step)==[]
 call(0x400db092,v,lst,0x80003af0)
 return rd(sym['fxstate146']+24*v)
def setupfx():
 initialize();clear(tab);use(tab)
 for t in range(16):put(0x80005308+4*t,t)
def words(count):
 out=[]
 for j in range(count):
  for i in [0,1]:half(0x80005e60+168+146*i+180,0x4000)
  half(0x80005e60+34,3 if not j else 0)
  a=transmit()
  for t in [0,1]:a[t]=r16(0x80005e60+168+146*t+180)
  out.append(a)
 return list(zip(*out))
if __name__=='__main__':
 setupfx()
 ms=[0,1,2,3,4,6,7,8]
 for i,m in enumerate(ms):
  t=2*i
  for j in (t,t+1):
   call(env['select97'],snd(j),0,m)
   if not m:call(env['ext_set'],snd(j),16,0x7777)
  putfx(t,m)
  for pos,(slot,n) in targets(m).items():
   val(t+1,slot,n-63 if slot==117 else n)
 save()
 before=[row(snd(i)) for i in range(16)]
 for i,m in enumerate(ms):
  t=i*2
  assert applyfx(t)==sum(1<<pos for pos in targets(m)),(t,hex(rd(lst+1612)),rd(sym['fxstate146']+t*24))
 a=words(24)
 for i,m in enumerate(ms):
  t=i*2
  print(m,'kit',before[t][8:16],'reference',before[t+1][8:16],a[t][:8],a[t+1][:8])
  assert a[t]==a[t+1],(m,a[t][:10],a[t+1][:10])
 assert before==[row(snd(i)) for i in range(16)]
 print('PASS all eight inserts at the DSP control link, kit rows untouched')
 t=10
 assert setlane(t,5,9,0x621,back)
 assert applyfx(t,5,False)==255
 call(env['collect105'],t,0,127,7<<8)
 a=words(8)
 print('MIX+LFO',a[t][0]&127)
 assert a[t][0]&127==40 and a[t][1:]==a[t+1][1:]
 assert applyfx(t,6,True)==0
 a=words(8)
 assert (a[t][0]&127)==(before[t][13]&127)
 assert applyfx(t)==255
 call(env['select97'],snd(t),0,7)
 a=words(8)
 assert (a[t][0]&127)==(row(snd(t))[13]&127)
 call(env['select97'],snd(t),0,6)
 a=words(8)
 assert (a[t][0]&127)==108
 put(0x80005308+t*4,13)
 a=words(8)
 assert (a[t][0]&127)==(row(snd(t))[13]&127)
 print('PASS lock-only merge, next note reset, insert swap, reassignment, LFO')
