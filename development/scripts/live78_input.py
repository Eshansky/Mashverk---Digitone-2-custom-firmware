"""Replay the panel's actual queue records in the packaged OS.
Drive the queue reader, stock key-event constructor and stock Screen key
handler (including its jump table). Stop the HW77 control at the original
unison branch, before the state of a real voice setup object is required.
"""
from pathlib import Path
import sys
rev=sys.argv[1] if len(sys.argv)>1 else '78'
assert rev in ('77','78')
src=Path('scripts/live77_ui_test.py').read_text()
if rev=='77':src=src.replace('../benchmarks/op4/hw41/','../backups/pre-hw78/',1)
else:src=src.replace('HW77','HW78')
startup=src.split('def openclose():')[0]
if rev=='77':
 startup=startup.replace('exec(Path("scripts/op4_coldfire.py").read_text()', '''exec(Path("scripts/op4_coldfire.py").read_text().replace('hw41/env.json','../../backups/pre-hw78/env.json')''')
exec(startup)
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
 print('HW78 voice dispatch, press, repeats, release, LEVEL, both tabs and exit OK')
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
 rest=src[src.index('assert not key(49) and not turn(1,1)'):]
 rest=rest.replace('assert key(49) and','assert switch() and').replace('and key(49)\n','and switch()\n')
 exec(rest)

