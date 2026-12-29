"""Record the actual packed ColdFire display during knob and key events."""
from pathlib import Path
exec(Path('scripts/live79_ui.py').read_text().split('if rev==\'77\':\n func(1)')[0])
out=Path('../benchmarks/op4/hw41/perf79.frames')
openclose()
seen=0
with out.open('wb') as f:
 def frame(ms):
  global seen
  assert call(sy['live77_draw'],c)==1
  assert u.mem_read(c+32+1024,16)==guard
  f.write(struct.pack('>I',ms)+u.mem_read(c+32,1024))
  seen+=1
 frame(900)
 for k in range(1,6):
  # All steps are queue inputs, including the FUNC return to neutral.
  for d,t in ([(-4,12),(4,24)] if k<3 else [(6,14)]):
   for j in range(t):
    assert turn(k,d)
    frame(370 if j==t-1 else 65)
  func(1);turn(k,1);func(0)
  assert val(k)==0
  frame(270)
 assert key(12) and key(14)
 frame(450)
 for i in (0,1,7,9,10,12,15):
  assert key(25+i);frame(140)
 frame(500)
 assert key(11)
 frame(750)
openclose()
print('Raw emulated frames',seen)
