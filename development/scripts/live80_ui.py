"""Replay the panel's actual queue records in the packaged OS.
Drive the queue reader, stock key-event constructor and stock Screen key
handler (including its jump table). Stop the HW77 control at the original
unison branch, before the state of a real voice setup object is required.
"""
from pathlib import Path
import sys
rev='80'
assert rev in ('77','80')
src=Path('scripts/live77_ui_test.py').read_text()
if rev=='77':src=src.replace('../benchmarks/op4/hw41/','../backups/pre-hw78/',1)
else:src=src.replace('HW77','HW80')
startup=src.split('def openclose():')[0]
if rev=='77':
 startup=startup.replace('exec(Path("scripts/op4_coldfire.py").read_text()', '''exec(Path("scripts/op4_coldfire.py").read_text().replace('hw41/env.json','../../backups/pre-hw78/env.json')''')
exec(startup)
put(c+20,c+1200)
# Supply a known A01/track 1 context and 120.0 BPM in the emulated control frame.
put(0x42c5a9a0,kit-0xef3700)
u.mem_write(0x42431a6c,b'\0')
u.mem_write(kit+20,bytes([100,0]))
u.mem_write(0x80005e60+216,struct.pack('>H',14400))
from dnfw.waverider import coldfire as cf
ev,screen=0x8006a000,0x8006b000
u.mem_write(0x40001928,bytes.fromhex('203c')+struct.pack('>I',q)+bytes.fromhex('4e75'))
assert rd(cf.UI_POP_SITE+2)==sy['smp_ui_pop']
assert rd(cf.SCREEN_SITE+2)==sy['wr_screen']
assert rd(cf.POLL_SITE+2)==sy['wr_poll']
trace=[]
def hit(uc,pc,length,data):trace.append(pc)
for pc in [0x4005ef80,cf.REC_COMBO_SITE,0x4005f00c,0x4002916c,cf.REC_COMBO_EXIT,sy.get('live77_combo',0x4011ea6a)]:
 u.hook_add(UC_HOOK_CODE,hit,begin=pc,end=pc)
until=None
def breakpoint_at(uc,pc,length,data):
 if until==pc or pc==0x80001000:uc.emu_stop()
for pc in (0x4002f184,0x4002f178,0x4002f206,0x4005f00c,0x4005efa6,0x80001000):
 u.hook_add(UC_HOOK_CODE,breakpoint_at,begin=pc,end=pc)
def go(a,b):
 global until
 until=b
 try:u.emu_start(a,0,count=100000)
 except Exception:
  print('fault',hex(u.reg_read(UC_M68K_REG_PC)),hex(u.reg_read(UC_M68K_REG_A7)),hex(u.reg_read(UC_M68K_REG_A2)),hex(u.reg_read(UC_M68K_REG_D0)),list(map(hex,trace)))
  raise
 until=None
 assert u.reg_read(UC_M68K_REG_PC)==b,(hex(a),hex(b),hex(u.reg_read(UC_M68K_REG_PC)))
def voice_key(flags,end=0x80001000,drop=False,code=50):
 # The only queue stub is blocking receive. Use the actual JSR in the UI loop.
 put(q,0,code,flags,0)
 u.reg_write(UC_M68K_REG_A7,sp)
 u.reg_write(UC_M68K_REG_D2,ev)
 go(0x4002f178,0x4002f184)
 assert u.reg_read(UC_M68K_REG_D0)==q
 assert (u.mem_read(q,1)[0]==255)==drop
 if drop:
  go(0x4002f184,0x4002f178)
  return
 go(0x4002f184,0x4002f206)
 assert (rd(ev+12),rd(ev+16))==(code,flags)
 put(sp,0x80001000,screen,ev)
 u.reg_write(UC_M68K_REG_A7,sp)
 go(0x4005ed12,end)
 if end==0x80001000:assert u.reg_read(UC_M68K_REG_A7)==sp+4
def openclose():
 trace.clear()
 old=rd(state);put(sy['smp_overlay_dirty'],0)
 func(1)
 for flags in (3,11,11):
  voice_key(flags)
  assert rd(state)==old and cf.REC_COMBO_SITE not in trace
 voice_key(18)
 assert trace.count(cf.REC_COMBO_SITE)==1 and trace.count(sy['live77_combo'])==1,trace
 assert not set((0x4005f00c,0x4002916c)).intersection(trace)
 assert rd(state)==(0 if old else 1) and rd(sy['smp_overlay_dirty'])==1
 func(0)
def switch():
 old=rd(state)
 assert old in (1,2)
 voice_key(1);assert rd(state)==old
 voice_key(16,drop=True)
 assert rd(state)==3-old
 return True
if rev=='77':
 func(1);voice_key(3);voice_key(18,end=0x4005f00c)
 assert rd(state)==0 and cf.REC_COMBO_SITE in trace
 print('HW77 reproduced: stock unison branch, PERF closed')
else:
 voice_key(1);voice_key(16,end=0x4005efa6)
 assert not rd(state) and cf.REC_COMBO_SITE not in trace
 func(1);voice_key(3,code=49);voice_key(18,code=49);func(0)
 assert not rd(state)
 # A release alone must be enough. In particular no stale queue state
 # may be required once the OS classified FUNC+VOICE.
 voice_key(18);assert rd(state)==1
 voice_key(18);assert rd(state)==0
 openclose();switch();openclose()
 for i in range(10):
  openclose();openclose()
 print('HW80 voice dispatch, press, repeats, release, LEVEL, both tabs and exit OK')
 # Exercise the actual redraw wrappers over a stock screen with an empty view list.
 screen=0x44040000
 put(c+20,c+1200) # native canvas opacity plane, separate from pixel data
 put(screen+20,screen+20,screen+20,screen+20,0)
 def repaint():
  assert rd(sy['smp_overlay_dirty'])
  assert call(rd(cf.POLL_SITE+2),screen)&255
  assert rd(sy['smp_overlay_dirty'])==0 and u.mem_read(screen+32,1)[0]
  call(rd(cf.SCREEN_SITE+2),screen,c)
  assert u.mem_read(screen+32,1)[0]==0
  return bytes(u.mem_read(c+32,1024))
 openclose()
 main_frame=repaint()
 assert len(set(main_frame))>12
 switch()
 tracks_frame=repaint()
 assert main_frame!=tracks_frame and len(set(tracks_frame))>5
 openclose()
 inactive=repaint()
 assert inactive!=main_frame and inactive!=tracks_frame
 print('Stock redraw loop and two separate canvases OK')

assert rd(state)==0
openclose()
draw('perform')
for i,name in enumerate(('filter','tail','dub','wash','brake')):
 assert turn(i+1,19 if i<2 else 43)
 draw(name)
 if not i:
  assert turn(1,-38)
  draw('lowpass')
  func(1);turn(1,1);func(0)
  draw('center')
assert key(14) and rd(state)==2
draw('tracks_all')
for j in (1,3,7,10,12,13):assert key(25+j)
draw('tracks')
assert key(11) and rd(state)==1
openclose()
print('All 5 effect displays and track masks rendered')

# Stub RTOS locks and the UART sink only. Exercise the firmware's actual
# LED singleton, claim tables, view walk, palette cache and 0xB9 packet.
lm=0x44043000
put(0x446478e0,lm)
sent=[]
walks=[]
for addr in (0x400015a0,0x400016d2,0x4000241e,0x4000242e,0x4000220c):
 u.mem_write(addr,bytes.fromhex('70014e75'))
def uart(uc,pc,length,data):
 a=uc.reg_read(UC_M68K_REG_A7)
 assert rd(a+4)==3
 sent.append(bytes(uc.mem_read(rd(a+8),3)))
def visit_walk(uc,pc,length,data):walks.append(pc)
u.hook_add(UC_HOOK_CODE,uart,begin=0x4000220c,end=0x4000220c)
u.hook_add(UC_HOOK_CODE,visit_walk,begin=0x4011d3b2,end=0x4011d3b2)
assert rd(cf.LED_SITE+2)==sy['live79_led']
def lights(mask,dirty=True):
 u.mem_write(screen+33,b'\0')
 call(rd(cf.POLL_SITE+2),screen)
 assert u.mem_read(screen+33,1)[0]==int(dirty),(mask,dirty)
 call(0x4002c3c6,lm)
 sent.clear();walks.clear()
 expected=[]
 if mask is not None:
  for i in range(16):
   v=129 if mask&(1<<i) else 115
   if u.mem_read(0x466b7420+25+i,1)[0]!=v:
    expected.append(bytes((185,25+i,v)))
 call(rd(cf.LED_SITE+2),screen)
 assert len(walks)==1
 assert sent==expected,(sent,expected)
 for i in range(1,54):
  claimed=mask is not None and 26<=i<=41
  assert rd(lm+40+4*i)==(2 if claimed else 0),i
  if claimed:
   val79=129 if mask&(1<<(i-26)) else 115
   assert rd(lm+256+4*i)==val79
   # Next claimant must not overwrite the current frame.
   call(0x4002c318,lm,i,2,17)
   assert rd(lm+256+4*i)==val79
 if mask is None:
  call(0x4002c318,lm,26,2,17)
  assert rd(lm+256+4*26)==17
openclose()
lights(None,False)
assert key(14)
lights(rd(state+4))
assert key(10)
lights(65535)
lights(65535,False)
assert key(12)
lights(0)
for i in range(16):
 assert event(i+25,1) and event(i+25,9) and event(i+25,16)
 assert rd(state+4)==(2<<i)-1
 lights((2<<i)-1)
assert key(10,2) and rd(state+4)==0
lights(0)
assert key(11)
lights(None)
assert key(14)
lights(0)
openclose()
lights(None)
print('LED driver PASS: all 16 TRIGs, 129/115, exact UART changes, release on page and PERF exit')

assert not turn(1,1) and not key(13) and not key(14)
openclose()
assert rd(state)==1 and not key(20) and not key(21)
for k in range(1,9):
 lo,hi=(-63,63) if k<3 else (0,127) if k<=5 else (0,0)
 for d in [1,2,3,4,8,-2,-4,-1,127,-128,5,4]:
  want=max(lo,min(hi,val(k)+d+max(0,abs(d)-3)*(1 if d>0 else -1)))
  assert turn(k,d) and val(k)==want,(k,d,want,val(k))
 func(1);turn(k,1);func(0);assert val(k)==0
for k in (13,15):
 assert key(k) and rd(state)==1
for k in (11,14,14,11):
 assert event(k,1) and rd(state)==2
 assert event(k,9) and rd(state)==2 and event(k,16)
 assert turn(1,4) and val(1)==0
 assert key(k) and rd(state)==1
assert not key(25)
assert key(10) and key(12) and key(27) and rd(state+4)==4
assert key(11) and rd(state)==1
for k,d in enumerate((25,22,32,30,40),1):assert turn(k,d)
assert [val(k) for k in range(1,9)]==[47,41,61,57,77,0,0,0]
print('Encoder gain, bounds, FUNC, vertical arrows and transport PASS')
# Measure the real control-frame producer. 2 voices on T3, others on T9.
exec(src[src.index('F=0x80005e60'):src.index('packets=[]')])
packets=[]
for b in range(8):
 frame();r=msg(256)
 packets.append(r)
 for i in range(16):
  for j,v in [(82,32),(83,55),(85,78),(86,12),(87,27),(88,56),(90,110)]:
   assert (voice(i,j)!=v<<8)==(i in (3,7) and j in [83,85,86,87]),(i,j,voice(i,j))
 assert r&256
print('packets',[hex(r) for r in packets])
assert [r>>12 for r in packets[1::2]]==[1,2,3,5]
assert [r&0xeff for r in packets[1::2]]==[0x800+111,0x800+111,111,111]
assert all(r==0x9bab for r in packets[::2]),packets
assert key(10) and key(12) and rd(state+4)==0
frame()
assert all(voice(i,90)==110<<8 for i in range(16))
assert msg()==0x9aab
assert key(11) and key(12) and not any(val(i) for i in range(1,9))
frame()
assert msg()==0x442b
assert bytes(u.mem_read(kit,19000))==orig
assert turn(5,60)
openclose()
assert rd(state)==val(5)==0 and not key(49)
assert msg()==0x442b
for k in range(128):
 hw(kit+18800,k<<8)
 for ping in [0,256]:
  assert msg(ping)==(ping|(0x4400|k if k else 0))
assert msg(0x401)==0x401
openclose()
assert key(10) and key(10) and key(11)
for k in range(1,6):assert turn(k,65 if k in (3,4) else 42)
for i in range(32):frame()
print("Full sends",voice(0,86),voice(0,87), "AMP",voice(0,90))
for i in range(16):
 assert 110*256<voice(i,86)<=32512 and 110*256<voice(i,87)<=32512
 assert voice(i,88)==56<<8 and voice(i,83)>55<<8 and voice(i,85)>78<<8
 assert voice(i,90)==110<<8
assert turn(2,-42)
frame()
assert all(voice(i,83)<55<<8 and voice(i,85)<78<<8 for i in range(16))
assert key(12)
for i in range(36):frame()
assert all(voice(i,86)==12<<8 and voice(i,87)==27<<8 and voice(i,90)==110<<8 for i in range(16))
assert turn(5,45) and key(2)==False
assert rd(state)==0 and val(5)==0 and not turn(5,1)
print('Mask, BRK global, TAIL both directions, sends, untouched volume, DIFF and exit PASS')
