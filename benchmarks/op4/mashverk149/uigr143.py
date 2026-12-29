from pathlib import Path
exec(Path(__file__).with_name('compknobs139.py').read_text().split('msg=0x80073000')[0])
SH=0x4689f000
p0=None
for i,h in enumerate((0,5,10,15,0)):
 put(SH,10+i)
 put(0x4058e8d4,300*(i+1))
 put(SH+96,h,0,0,0,16,0,0)
 view0=pixels(handler())
 show('COMP'+str(h))
 print('meter',h,rd(SH+68),rd(SH+72))
 assert rd(SH+68)==17 and rd(SH+72)==h
 if p0 is None:p0=view0
 diff=p0^view0
 assert len(diff)==6*h and all(19<=x<=21 and 5<=y<=48 for x,y in diff),(len(diff),diff)
print('PASS COMP indicator independent of 8 controls')
