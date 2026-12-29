"""Check dynamic page labels, graph extents, level scale, redraw throttling and page exit."""
from pathlib import Path
exec(Path(__file__).with_name('demo137.py').read_text().split('def frame(')[0])
def text_at(p):
 return bytes(u.mem_read(rd(p),20)).split(b'\0')[0]
def check_names(src):
 names=[text_at(0x468fffcc+60*id+ofs) for id in [322,323] for ofs in [40,48]]
 assert names==([b'Hold Time',b'HOLD',b'Sensitivity',b'SENS'] if src else [b'Decay Time',b'DEC',b'Sustain Level',b'SUS']),(src,names)
 assert text_at(rec137)==text_at(rec137+4)==(b'Env Follower' if src else b'Mod Envelope'),(src,text_at(rec137))
real=0x4210c08c
put(0x800052a0,real)
for tr in [0,15,2,1,0]:
 u.mem_write(0x42431a6c,bytes([tr]))
 sound=real+52+tr*1163
 u.mem_write(sound+222,b'\x07')
 for src in [0,1,16,0,8,0]:
  call(env['lfo4_on_set'],sound,107,src<<8,0)
  assert call(env['lfo4_page_for'])==rec137
  check_names(src)
put(0x800052a0,kit)
print('PASS page names and parameter records on 30 changes of track and mode')
def bars(s):
 return sum((118,k) in s for k in range(36,51,2))
for ix,s in enumerate([1,16,9,0,16,0,2]):
 meter(s,0)
 pic=draw137(s)
 check_names(s)
 assert all(18<=x<=124 and 0<=yy<54 for x,yy in pic)
 if s:
  assert bars(pic)==0
  for id in ids:
   lockedpic=draw137(s,lock=[id])
   assert lockedpic!=pic,(s,id)
print('PASS ENV and follower draw path and eight lock cells')
for i,ms in enumerate([0,63,64,511,512,2559,2560,4095,4096,8192,12288,16384,24576,32767]):
 meter(1,ms);n=bars(draw137(1))
 assert n==[0,0,1,1,2,2,3,3,4,5,6,7,8,8][i],(ms,n)
print('PASS meter silence, thresholds and maximum')
# Test same refresh callback used by the screen, with unrelated views stubbed.
from unicorn import UC_HOOK_CODE
for name in ['sl_screen','live77_draw','smp_question_up','smp_view_of','gr_visible','rec_poll','jmp_poll','live79_poll']:
 if name in sy:u.mem_write(sy[name],bytes.fromhex('70004e75'))
for addr in (0x4011d32a,0x4011d2fe,0x4011d2f4):u.mem_write(addr,bytes.fromhex('70004e75'))
dirty=[];stamp=0x4058e8d4
u.hook_add(UC_HOOK_CODE,lambda *a:dirty.append(rd(stamp)),begin=0x4011d2fe,end=0x4011d2fe)
def poll(t):
 put(stamp,t & 0xffffffff);call(sy['wr_poll'],view)
poll(500)
for now in (1000,0xffffffef):
 dirty.clear();put(stamp,now);meter(1,0);draw137(1)
 meter(1,28000);poll(now+1)
 meter(1,0)
 for n in [4,16,50,74]:poll(now+n)
 assert not dirty,dirty
 poll(now+75)
 assert dirty==[(now+75)&0xffffffff],dirty
 assert bars(draw137(1))==8
 for n in [88,140,149]:poll(now+n)
 assert len(dirty)==1
 poll(now+150);assert len(dirty)==2
 assert bars(draw137(1))==0
 for n in [173,240,315,401]:poll(now+n)
 assert len(dirty)==2
 call(sy['wr_screen'],view,c);assert not rd(0x4689f040)
 meter(1,22000);poll(now+578);assert len(dirty)==2
print('PASS 20 Hz meter limit, transient hold, silence, page exit and timer wrap')
for param in range(4):
 seen=set()
 for v in range(128):
  args=[20,70,83,53];args[param]=v
  p=draw137(1,args,lock=[ids[param]])
  assert all(18<=x<=124 and 0<=yy<54 for x,yy in p)
  g=frozenset((x,y) for x,y in p if y>=34 and x<=110)
  assert all(22<=x<=109 and 34<=yy<=51 for x,yy in g),(param,v)
  assert set(x for x,y in g)==set(range(22,110)),(param,v)
  seen.add(g)
 assert len(seen)>=10
 print('Parameter',param,'distinct graph frames',len(seen))
print('PASS 512 controlled frames, all values per parameter')
