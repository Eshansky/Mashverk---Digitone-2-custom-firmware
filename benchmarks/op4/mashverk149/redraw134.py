"""Measure the packaged renderer, UI wakeups and isolated IRQ cost, with mock panel and transport."""
from pathlib import Path
src=Path(__file__).with_name('display134.py').read_text()
exec(src[:src.index('fig=[]')])
from unicorn import UC_HOOK_CODE
# Run every mode with low and high tempo as well as the 120 BPM reference.
for bpm in (60,120,180):
 tempo(bpm)
 for which in (0,1):
  for mode in range(12):
   if mode==11:edit(1-which,slot=2)
   reset();edit(which,mode=mode,spd=64)
   span=(3*dr.duration(64)+1)//2 if mode<5 else 90000//bpm
   vals=[cursor(at(50000+span*i//4)) for i in range(5)]
   if mode in (9,11):assert len(set(vals))>1
   elif mode==10:assert len(set(vals[:4]))==1
   else:
    for i,m in enumerate(vals):
     t=i/4
     if mode>=5:t%=1
     h=[(1-t)**4,1-t,1-abs(2*t-1),t,t**4,1-t,1-abs(2*t-1),int(t<.5),t][mode]
     assert abs(m-25-h*94)<1,(mode,bpm,vals)
 print('Both pages, 12 shapes at',bpm,'BPM PASS')
def count(fn):
 tally=0
 def tick(*args):
  nonlocal tally
  tally+=1
 hook=u.hook_add(UC_HOOK_CODE,tick)
 try:fn()
 finally:u.hook_del(hook)
 return tally
reset();edit(0);tempo(120);at(110000)
print('Animated frame CPU guest instructions',count(lambda:at(110060)))
edit(0,depth=0);print('Static frame CPU guest instructions',count(lambda:at(110100)))
# The OS draws a different page. Empty draw callbacks stand in for unrelated views.
for name in ['sl_screen','live77_draw','smp_question_up','smp_view_of','gr_visible','rec_poll','jmp_poll','live79_poll']:
 if name in sy:u.mem_write(sy[name],bytes.fromhex('70004e75'))
for addr in (0x4011d32a,0x4011d2fe,0x4011d2f4):u.mem_write(addr,bytes.fromhex('70004e75'))
dirty=[]
u.hook_add(UC_HOOK_CODE,lambda *a:dirty.append(rd(stamp)),begin=0x4011d2fe,end=0x4011d2fe)
def poll(tick):
 put(stamp,tick)
 call(sy['wr_poll'],view)
poll(110110);dirty.clear()
edit(0);at(120000)
for offset in (0,5,20,39):poll(120000+offset)
assert not dirty,dirty
poll(120040)
assert dirty==[120040],dirty
at(120040);call(sy['wr_screen'],view,c);assert not rd(sy['cy_watch134'])
poll(120100);assert len(dirty)==1,dirty
edit(0,mode=1);at(121000);at(122000);poll(122080)
assert len(dirty)==1
put(sy['cy_hit134'],122090);poll(122100)
assert dirty[-1]==122100
assert cursor(at(122100))>115
print('PASS redraw at most 37.5 Hz, screen exit disarms, one shot idle until a new trigger')
u.mem_map(0x4e6d0000,0x20000)
u.mem_write(0x46860000,bytes.fromhex('4e75'))
def tdm(watch,mask):
 put(sy['cy_watch134'],watch)
 u.mem_write(0x80005e82,struct.pack('>H',mask))
 return count(lambda:call(sy['smp_tdm'],0))
base=tdm(0,0)
print('TDM callback outside receiver',base,'observer no note delta',tdm(1,0)-base,'16 note-ons delta',tdm(1,65535)-base)
