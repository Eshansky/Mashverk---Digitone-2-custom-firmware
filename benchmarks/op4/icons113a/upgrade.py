from bankemu import *
import subprocess,os
# Obtain old eMMC image on stdin/stdout pipes. Never use hardware.
src="""
from bankemu import *
import sys
assert CANDIDATE.read_bytes()==Path('../builds/HW108/DN2-HW108-OS1.11.syx').read_bytes()
d=Disk();mark(d);g=Emu(d)
assert g.boot()[:2]==(4,2)
for j in range(1,10):upload(g,fixture(120+2*j),('/S%02d'%j).encode()+bytes(1))
sys.stdout.buffer.write(d.data)
"""
env=os.environ.copy();env['PYTHONPATH']=str(ROOT.parent/'twin108-lab')+':'+env['PYTHONPATH']
d=Disk()
old=subprocess.check_output([sys.executable,'-c',src],env=env)
assert len(old)==len(d.data)
d.data[:]=old
g=Emu(d,real=True)
st=g.boot();assert st[:2]==(4,2) and st[4]==9 and not d.w,st
for j in range(1,10):fetch(g,('/S%02d\0'%j).encode(),fixture(120+2*j))
print('HW108 released SysEx -> nine emulated samples -> HW113a. Original slot numbers and bytes exact. Zero activation, zero writes on mount. PASS')
assert g.ask(0x20,b'/S02\0')==b'\1'
upload(g,fixture(131076),b'/S08\0')
new=bytes(d.data);sz=1<<20
assert [j for j in range(1,65) if new[(j-1)*sz:j*sz]!=old[(j-1)*sz:j*sz]]==[2,8]
g=Emu(d)
assert g.boot()[4]==8
for j in range(1,10):
 if j==2:continue
 fetch(g,('/S%02d\0'%j).encode(),fixture(131076 if j==8 else 120+2*j))
print('Only eMMC regions 02,08 changed. HW108 samples in remaining seven untouched and readable PASS')
# Exhaustive stop and corruption injection at both delete headers and both three-page replacement copies.
del g
for which in ('delete','replace'):
 for bad in ('stop','corrupt'):
  for k in range(2 if which=='delete' else 8):
   d.w.clear();d.data[:]=old;d.stop=d.corrupt=None
   g=Emu(d);assert g.boot()[:2]==(4,2)
   setattr(d,bad,k)
   p=b'/S05\0';prev=fixture(130);nx=fixture(131076)
   if which=='delete':reply=g.ask(32,p)
   else:
    t=reserve(g,p,nx)
    for z in range(0,len(nx),32768):assert g.ask(70,block(t,nx[z:z+32768],z))[0]
    reply=g.ask(65,be(t,len(nx)))
   assert reply[0]==0,(which,bad,k)
   assert not g.ask(32,b'/S03\0')[0]
   assert all(4<=((a-FIRST)//2048)<5 for a,n in d.w)
   del g;gc.collect()
   g=Emu(d);st=g.boot()
   assert st[:2] in ((4,2),(4,3))
   for j in range(1,10):
    if j!=5:fetch(g,('/S%02d\0'%j).encode(),fixture(120+2*j))
   r=g.ask(34,p)
   if r[0]:fetch(g,p,nx if val(r[5:])==len(nx) else prev)
   else:assert which=='delete' and st[4]==8
   del g;gc.collect()
  print(which,bad,'all write boundaries: never falsely acknowledged, no partially visible PCM, 8 other slots intact PASS')
