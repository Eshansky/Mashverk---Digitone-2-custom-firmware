"""Test the actual wr_screen wrapper and slot popup against the firmware canvas."""
from pathlib import Path
exec(Path(__file__).with_name('display134.py').read_text().split('fig=[]')[0])
# Only mock services outside the screen. Call the actual compiled SYN page inside SCREEN_DRAW.
for name in ['sl_screen','live77_draw','smp_question_up','smp_view_of','gr_visible','rec_poll','jmp_poll','live79_poll']:
 if name in sy:u.mem_write(sy[name],bytes.fromhex('70004e75'))
u.mem_write(0x4011d32a,bytes.fromhex('4ef9')+struct.pack('>I',sy['wr_page_draw']))
for addr in (0x4011d2fe,0x4011d2f4):u.mem_write(addr,bytes.fromhex('70004e75'))
def display(which,slot,age=0,key=4):
 edit(which,slot=slot,depth=0)
 put(stamp,10000+age)
 put(sy['smp_knob_at'],10000);put(sy['smp_knob_code'],key)
 return pixels(sy['wr_screen'])
def banner(a):return frozenset((x,z)for x,z in a if z>=54)
def pct(a):return sum(1 for x,z in banner(a) if 19<=x<=126)
def whole(name,frames):
 scale=5;out=b''
 for m in frames:
  for z in range(63,-1,-1):
   out+=(b'\0'+b''.join(bytes([255 if (x,z) in m else 10])*scale for x in range(128)))*scale
  out+=(b'\0'+bytes([48])*640)*10
 (y/(name+'.png')).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',640,len(frames)*330,8,0,0,0,0))+chunk(b'IDAT',zlib.compress(out))+chunk(b'IEND',b''))
examples=[]
for which in (0,1):
 a=display(which,2)
 assert 550<pct(a)<960,pct(a)
 assert not any(x<19 or x>126 for x,z in banner(a))
 assert not banner(display(which,2,age=1500))
 assert not banner(display(which,2,key=5))
 assert banner(display(which,2,age=1499))==banner(a)
 examples.append(a)
 for v in [1,52,128,99]:
  b=display(which,v)
  assert banner(b)!=banner(a)
  if v==128 and which==0:examples.append(b)
addr=0x468a0000+72+20
for test in (b'Basic Sine2Saw',b'Basic Sine2Tri',b'Very long wavetable with many extra letters-010',b'Very long wavetable with many extra letters-111'):
 u.mem_write(addr,test.ljust(52,b'\0'))
 ab=display(0,2);examples.append(ab)
assert banner(examples[-2])!=banner(examples[-1])
assert banner(examples[-3])!=banner(examples[-4])
assert all(wave(p)==wave(examples[-1]) for p in examples[-4:])
whole('SLOT134',[examples[0],examples[1],examples[-1]])
print('PASS two SLOT popups, 1s timeout, both oscillators, other knobs excluded, long titles retain suffix, plot identical')
u.mem_write(0x468a0000,(y/'directory.bin').read_bytes())
for which in (0,1):
 edit(which,slot=1,pos=60,depth=12)
 put(sy['smp_knob_code'],0);put(stamp,30000)
 regs=[(22,44,42,50),(49,68,42,50),(74,96,42,50),(100,122,42,50),(22,44,7,11),(48,70,7,11),(74,96,7,11),(100,122,7,12)]
 for j,(xl,xr,yl,yr) in enumerate(regs):
  v0=words[dr.ids[8*which+j]];distinct=set()
  for n in ([0,1,2,3,4,5,6,7,8,9] if j==7 else [0,32,64,96,127]):
   words[dr.ids[8*which+j]]=n<<8
   z=render()
   part=frozenset((x,y1)for x,y1 in z if xl<=x<=xr and yl<=y1<=yr)
   distinct.add(part)
   locked=[dr.ids[8*which+j]];assert render()!=z;locked=[]
  words[dr.ids[8*which+j]]=v0
  assert len(distinct)>=5,(which,j,len(distinct))
 print('OSC',which+1,'8 native control regions and p-lock highlighting PASS')
# Check all 128 indices when idle or turning, as well as both ends of the numeric box.
text=[]
for s in range(1,129):
 z=display(0,s,key=0)
 rect=frozenset((x,y0)for x,y0 in z if 100<=x<=122 and 41<=y0<=51)
 assert all((x,y0) not in rect for x in (109,120) for y0 in range(43,50)),s
 assert all((x,y0) in rect for x in (101,121) for y0 in range(43,50)),s
 text.append(rect)
assert len(set(text))==128
print('PASS 128 different slot numbers with blank pixels to left and right')
