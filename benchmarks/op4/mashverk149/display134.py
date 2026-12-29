"""Drive the compiled CYCLE UI using the real 1.11 canvas, synthetic note events and boot cache."""
from pathlib import Path
import json,hashlib
exec(Path(__file__).with_name('pages127.py').read_text())
print(file.name,hashlib.sha256(file.read_bytes()).hexdigest())
stamp=0x4058e8d4
def tempo(bpm):u.mem_write(0x80005f38,struct.pack('>H',120*bpm))
def at(tick):
 put(stamp,tick&0xffffffff)
 return render()
def cursor(p):
 hot=[x for x in range(24,121) if all((x,y0) in p for y0 in range(14,18))]
 m=[x for x in range(25,120) if x-1 in hot and x+1 in hot and (x,14) in p and (x,17) in p and (x,15) not in p]
 assert len(m)==1,hot
 return m[0]
def wave(p):return frozenset((x,z) for x,z in p if 22<=x<=121 and 19<=z<=40)
def edit(osc,slot=2,pos=0,spd=64,depth=63,mode=6):
 global words,page
 page=osc
 for i,n in [(2,pos),(3,slot-1),(4,spd),(6,64+depth),(7,mode)]:words[dr.ids[8*osc+i]]=n<<8
def reset():
 u.mem_write(sy['cy_preview134'],bytes(48))
 put(sy['cy_hit134'],0)
def physical(pos):return 25+(94*pos+63)//127
tempo(120)
reset()
fig=[];icons=[]
for mode in range(12):
 edit(0,mode=mode)
 pic=at(10000+20000*mode)
 icons.append(frozenset((x,z)for x,z in pic if x>=101 and 7<=z<=12))
 fig.append(pic)
assert len(set(icons))==12
png('ANIM134',fig,2,3)
for page in (0,1):
 tempo(120)
 for mode in range(12):
  if mode==11:edit(1-page,slot=2)
  reset();edit(page,mode=mode)
  period=(dr.duration(64)*3+1)//2 if mode<5 else 750
  tm=0xfffffff0
  pp=[at(tm+round(phase*period/8)) for phase in range(17)]
  ms=list(map(cursor,pp))
  if mode<9:
   for k in range(17):
    x=round(k*period/8)/period;x=min(x,1) if mode<5 else x%1
    amp=[(1-x)**4,1-x,1-abs(2*x-1),x,x**4,1-x,1-abs(2*x-1),int(x<.5),x][mode]
    assert abs(ms[k]-25-94*amp)<=1.35,(page,mode,k,ms,amp)
  elif mode==10:assert len(set(ms[:8]))==1 and len(set(ms))>1,ms
  assert len(set(map(wave,pp)))>=2,(mode,ms)
  assert rd(sy['cy_moving134'])==(mode>=5)
  print('OSC',page+1,'mode',mode,ms[:9])
 for sp in (0,48,64,90,127):
  for bpm in (60,120,180):
   tempo(bpm)
   for mode in (1,3,6,8):
    reset();edit(page,mode=mode,spd=sp,depth=-48,pos=110)
    period=(dr.duration(sp)*3+1)//2 if mode<5 else round(90000*dr.beats[sp>>3]/bpm)
    a=cursor(at(30000));b=cursor(at(30000+period//2))
    assert (b>a if mode==1 else b<a),(page,mode,sp,bpm,a,b)
    assert abs(b-(25+94*(110/127-48/63*(1 if mode==6 else .5))))<5,(a,b)
 for depth,pos in [(0,48),(-64,0),(63,127)]:
  edit(page,pos=pos,depth=depth);p1=at(33105);p2=at(33405)
  assert p1==p2 and not rd(sy['cy_watch134'])
 for slot in [1,2,52,128,99]:
  reset();edit(page,slot=slot)
  q=at(39000);s1=at(39370)
  assert (q==s1)==(slot==99)
  if slot==99:assert not rd(sy['cy_watch134'])
print('PASS 12 distinct ANIM glyphs, 2 pages, real interpolated waveform, 60/120/180 BPM, APOS, empty slots and clock rollover')
# One shot retrigger. Stub only the bank transport in this isolated display test.
tempo(120);reset();edit(0,mode=3)
assert cursor(at(40500))==25 and cursor(at(41000))==119
assert rd(sy['cy_watch134'])==1
u.mem_map(0x4e6d0000,0x20000)
u.mem_write(0x46860000,bytes.fromhex('4e75'))
def hit(tick,track,voice):
 put(stamp,tick);put(0x80005308+4*voice,track)
 u.mem_write(0x80005e82,struct.pack('>H',1<<voice))
 call(sy['smp_tdm'],0)
 u.mem_write(0x80005e82,bytes(2))
hit(41100,1,0)
assert rd(sy['cy_hit134'])==0
hit(41200,0,15)
assert rd(sy['cy_hit134'])==41200 and cursor(at(41200))==25
page=2;at(41300);hit(41400,0,1)
assert not rd(sy['cy_watch134']) and rd(sy['cy_hit134'])==41200
print('PASS note edge on voice 16, other track ignored and SUB disarms screen')
# Both OSC pages photographed at the same clock time. No interpolation between screenshots.
tempo(120);reset()
edit(0,slot=52,pos=31,mode=6,spd=96,depth=44);one=at(48000);one=at(48600)
edit(1,slot=2,pos=90,mode=1,depth=-34);two=at(48600)
fil=[set(map(tuple,p)) for p in json.loads((y/'filter_examples134.json').read_text())]
png('HW143',[one,fil[0],two,fil[1],images[-1],fil[2]],2,4)
# Raw monochrome frames for the animation proof.
reset()
with (y/'cycle134.raw').open('wb')as f:
 for k in range(50):
  edit(0,slot=2,pos=0,mode=6,spd=96,depth=63);a=at(60000+k*60)
  edit(1,slot=52,pos=115,mode=8,spd=80,depth=-52);b=at(60000+k*60)
  for p in (a,b):
   for row in range(53,-1,-1):f.write(bytes(int((col,row) in p) for col in range(128)))
print('PASS 50 double frames from compiled UI')
