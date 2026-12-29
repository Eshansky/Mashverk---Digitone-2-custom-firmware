"""Read the real bank's file stems into a simulated directory and test both encoders."""
from pathlib import Path
exec(Path(__file__).with_name('popup134.py').read_text().split('examples=[]')[0])
paths=sorted((y.parent/'cycle-lab/LAB-ONLY').glob('*.wav'))
assert len(paths)==75
dirbase=0x468a0000
def record(k,title):
 assert len(title)<=51
 u.mem_write(dirbase+72*(k-1),struct.pack('>II',4160,0)+('WT%03d-10000-'%k).encode()+title.ljust(52,b'\0'))
def visible(k):
 a=display(0,k)
 assert 430<pct(a)<966,(k,pct(a))
 assert all(19<=x<=126 and 54<=z<=62 for x,z in banner(a)),k
 assert banner(a)==banner(display(1,k)),k
 return banner(a)
seen={}
for k,f in enumerate(paths,1):
 assert f.name.startswith('WT%03d-'%k)
 record(k,f.stem[12:].encode())
 a=visible(k)
 assert a not in seen,(seen.get(a),f)
 seen[a]=f
print('PASS 75 real CYCLE filenames distinct on both oscillators')
for name in ['i'*47,'|'*47,'!'*47,'Ш'*23,'a'*47]:
 rr=[]
 for suffix in ('0111','0999'):
  record(1,(name+suffix).encode())
  rr.append(visible(1))
 assert rr[0]!=rr[1],name
print('PASS 51-byte long titles including narrow glyphs and Cyrillic, preserved suffixes')
page=2
put(stamp,35000)
put(sy['smp_knob_at'],35000);put(sy['smp_knob_code'],1)
def tune(a,oct):
 words[dr.ids[16]]=int(256*a)
 words[dr.ids[18]]=oct<<8
 pic=render()
 return pic,frozenset((x,z) for x,z in pic if 19<=x<=46 and 27<=z<34)
for k in [0,1,31,52,52.75,64,76,76.125,115]:
 assert tune(k,0)[0]==tune(k+12,127)[0]
assert len(set(tune(k,0)[1] for k in [0,52,64,76,76.125,127]))==6
png('LOW134',[tune(0,127)[0],tune(0,0)[0]],1,4)
png('TUNE134',[tune(k,0)[0] for k in [52,64,76]],1,4)
print('PASS absolute SUB TUNE labels incl. cents and legacy -2 octaves')
pnt=0x80073a00
target=list(filter(bool,dr.screen))
vec=[1000]+list(reversed(target))+[1001]
put(pnt,pnt+20,pnt+20+4*len(vec))
put(pnt+20,*vec)
call(sy['op_sort'],pnt)
assert [rd(pnt+20+4*i) for i in range(len(vec))]==[1000]+target+[1001]
print('PASS OSC 1, OSC 2, SUB LFO sort of 23 destinations with both guard entries intact')
