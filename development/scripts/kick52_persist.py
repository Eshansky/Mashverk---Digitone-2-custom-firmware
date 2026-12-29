import sys
ty=14
import drum_layout
base=drum_layout.raw
def epraw(i,v):return base(1,v) if i==8 else round(v*256)
from op4_coldfire import *
from op4_layout import packed,tops
from random import Random
out=Path('../benchmarks/op4')
save,loadkit=0x400dde44,0x400ddc52
blob=0x80030000
dest=0x80050000
def sound(base,t):return base+52+1163*t
def snapshot(base,t):
 a=sound(base,t)
 return u.mem_read(a+222,1)[0],struct.unpack('>40H',u.mem_read(a+70,80))
def prepare(seed):
 rng=Random(seed)
 u.mem_write(kit,bytes(23921))
 for t in range(16):
  v=bytearray((out/'mac.bin').read_bytes())
  if t:
   for j,top in enumerate(tops+[9]*4+[127]*4):
    v[j]=0 if t==1 else top if t==2 else rng.randint(0,top)
  a=sound(kit,t)
  if t%2==0:
   import drum_layout as w;w.top[1]=127;w.top[8]=3;w.raw=epraw
   u.mem_write(a+222,bytes([ty]))
   for i,slot in enumerate(w.slots[:w.count(ty)]):
    val=rng.randint(0,12700)/100 if i==0 else rng.randint(0,w.top[i])
    u.mem_write(a+20+2*slot,struct.pack('>H',w.raw(i,val)))
   continue
  u.mem_write(a+222,b'\x06')
  for i,(slot,*_) in enumerate(params):
   u.mem_write(a+20+2*slot,struct.pack('>H',packed(i,v)))
 return [snapshot(kit,t) for t in range(16)]
pat,stored,back=0x80060000,0x80080000,0x800a0000
def encode(seed):
 expected=prepare(seed)
 for t in range(16):
  for j in range(3):
   u.mem_write(sound(kit,t)+22+16*j,struct.pack('>8H',0x7000,0x100,0x4000,(25+(seed+t+j*9)%40)<<8,0x100,0,0,0x5000))
 voices=8 if seed==1 else 1
 u.mem_write(kit+23841,bytes([voices]))
 assert call(save,blob,kit,0)&255
 lfos=[u.mem_read(sound(kit,t)+22,48) for t in range(16)]
 def verify_kit():
  u.mem_write(dest,bytes(23921))
  assert call(loadkit,dest,blob)&255
  # Give the firmware voice-count getter the loaded kit's allocation block.
  obj=0x80040000
  put(obj,obj+64);put(obj+64+40,obj+128)
  u.mem_write(obj+128,b'\x20\x3c'+struct.pack('>I',dest+23840)+b'\x4e\x75')
  assert call(0x40029054,obj,0)==voices
  print('VOICE SETUP track 1',voices)
  for t in range(16):
   assert snapshot(dest,t)==expected[t],(t,snapshot(dest,t))
   assert lfos[t]==u.mem_read(sound(dest,t)+22,48),t
  print('kit',seed,'16 tracks, 40 SYN words and 24 LFO words per sound OK')
 u.mem_write(pat,bytes(122478))
 u.mem_write(pat+27216,b"\xff"*70656)
 u.mem_write(pat+122196,b'\x00\x80')
 u.mem_write(pat+97872,b'\xff'*(80*258))
 for t in range(16):
  for step in (0,15,63,127):
   u.mem_write(pat+1701*t+2*step,b'\x03\x81')
   u.mem_write(pat+1701*t+256+step,bytes([60 if not t else 48+t]))
 # Extra note rows for four additional pitches at track 0, step 0.
 for j,note in enumerate([64,67,71,74]):
  u.mem_write(pat+27216+j*6,bytes([0,0,note,100,14,j+1]))
 for i in range(40):
  record=bytearray(b'\xff'*258)
  record[:2]=bytes([25+i,i%16])
  for step in (0,15,63,127):
   record[2+2*step:4+2*step]=struct.pack('>H',((seed+i+step)%127)*256+(123 if i in (18,23) else 0))
  u.mem_write(pat+97872+258*i,bytes(record))
 call(0x400de7a8,stored,pat,0)
 return (bytes(u.mem_read(blob,10415)),bytes(u.mem_read(stored,89084)),bytes(u.mem_read(pat,122478)),verify_kit)
banks={i:encode(i) for i in (1,2)}
assert banks[1][:2]!=banks[2][:2]
for seed in [1,2,1]:
 k,p,expected,verify=banks[seed]
 u.mem_write(kit,bytes(23921))
 u.mem_write(pat,bytes(122478))
 u.mem_write(blob,k)
 u.mem_write(stored,p)
 verify()
 u.mem_write(back,bytes(122478))
 assert call(0x400de616,back,stored,0)&255
 for offset,size in [(122196,2),(27216,49152)]+[(1701*t,384) for t in range(16)]+[(97872+258*i,258) for i in range(40)]:
  a=expected[offset:offset+size];b=u.mem_read(back+offset,size)
  assert a==b,(offset,[(i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y][:8])
 print('pattern',seed,'length, trig flags, step data, extra note rows, 40 lock rows OK')
