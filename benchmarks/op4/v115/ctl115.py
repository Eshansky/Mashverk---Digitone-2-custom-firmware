from live105 import *
initialize()
def fx(m):
 for i in range(16):call(env['select97'],snd(i),0,m)
def send(i,k,d,bank=0):call(env['collect105'],i,bank,k,(d<<8)&0xffffffff)
def st():return [row(snd(i)) for i in range(16)]
def allval(k,v):
 for i in range(16):val(i,k,v)
for mode in (2,3,4):
 fx(mode)
 for j in range(8):allval(120+j,0 if mode==3 and j==4 else 1 if mode==3 and j==5 else 64)
 before=st()
 for q in (9,127,0):
  w=[]
  for phase in range(8):
   for t in range(16):send(t,120+t%8,q if t<8 else -q, t%3)
   w.append(transmit())
  for t in range(16):
   p=[64]*8
   p[t%8]=min(127,64+q) if t<8 else max(0,64-q)
   if mode==3:
    L=8+p[0]**2*1000//16129;p[0]=L&255;p[4]=L>>8;p[5]=1
   assert [w[(j+1)%8][t]&255 for j in range(8)]==p
  assert before==st()
 print('Tape' if mode==2 else 'Disperser' if mode==4 else 'Reverse','all controls, immutable switches, positive/negative offsets, bounds, unchanged stored settings PASS')
fx(1)
allval(117,0);allval(118,1);allval(119,64)
for t in range(16):
 send(t,117,120 if t<8 else -120)
 send(t,119,4,1)
 send(t,119,-12,2)
w=transmit()
assert w==[0xb8fe]*8+[0xb880]*8,[hex(i)for i in w]
assert transmit()==[0xc0bf]*16
print('Shift, summed modulation, untouched range bit and clearing PASS')
# ADSR to insert, with three simultaneous LFOs targeting ENV DEP, FX MIX and SHIFT
allval(101,0);allval(104,119);allval(108,64)
half(0x80005e60+34,65535)
for t in range(16):
 send(t,108,16 if t<8 else -16)
 send(t,119,4,1)
 send(t,117,-7,2)
w=transmit()
print('ADS+DEP',hex(w[0]),hex(w[15]))
assert w==[0xe4b8]*8+[0xa4b8]*8,w
allval(108,80)
for t in range(8):send(t,101,98)
w=transmit()
assert (w[0]>>8&127)<67 and (w[15]>>8&127)==96
print('LFO to Mod Envelope ATK and bipolar DEP, envelope to Shift MIX PASS')
half(0x80005e60+34,0)
fx(0)
allval(112,0)
allval(116,0)
for i in range(16):call(env['ext_set'],snd(i),16,0)
for _ in range(12):
 for t in range(16):
  half(0x80005e60+168+146*t+180,0x4000)
  if t<8:send(t,116,127)
 transmit()
vol=[r16(0x80005e60+168+146*t+180)for t in range(16)]
print('Pulse output',vol)
assert vol==[0]*8+[0x4000]*8
print('Pulse DEP on 8 of 16 voices from bypass PASS')
