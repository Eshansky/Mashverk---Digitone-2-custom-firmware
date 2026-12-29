"""Follow the real task startup with display/storage/timer models enabled. No call to resume from this harness."""
from pathlib import Path
import sys,os,hashlib,struct
import candidate129 as pkg
CANDIDATE,TEST,load=pkg.syx,pkg.p,pkg.load
OUT=TEST
(TEST/'sections107').mkdir(exist_ok=True)
(TEST/'sections107/section_7_BLOB.bin').write_bytes(pkg.dsp)

import unicorn.m68k_const as K
from unicorn import UC_HOOK_CODE,UcError
from emu import symbols
from emu.longrun import build,spin
from emu.pit import Pits,intro_running
from emu.dtim import Dtims,Timers
import json
os.environ.update(DT2_MAIN_IMG=str(OUT/'cf.bin'),DT2_SECTIONS=str(TEST/'sections107'))
raw=CANDIDATE.read_bytes()
target=load(raw).container.find(3).unpack()
print('Input',CANDIDATE,hashlib.sha256(raw).hexdigest())
assert target==(OUT/'cf.bin').read_bytes()
profile=symbols.resolve(target)
m,ev,st,start,inq,at=build(str(TEST/'149.snap'),syx=str(CANDIDATE),unblock=True,softfloat=True,bitmap=True,dsp=True,slc=True,sdgate=True,esdhc=True)
intro=intro_running(m,profile.intro_pit3_isr)
timers=Timers(Pits(m,hold=intro),Dtims(m,channels=(3,),hold=intro))
if intro:at(profile.intro_done,lambda *_:timers.release())
u=m.uc
def read(pc,n=4):return int.from_bytes(u.mem_read(pc,n),'big')

from dnfw.mods import bootscreen,platform
from dnfw import bootanim
import brand146
spec=bootscreen.SPEC
source_ims=[brand146.wordframe(i,bootscreen) for i in range(brand146.FRAME_COUNT)]
aniz=dict(platform.split(target)[1])[b'ANIZ']
assert bootanim.decode(aniz)==source_ims
observed=[]
def sampled(uc,pc,*args):
 k=uc.reg_read(K.UC_M68K_REG_D3)
 src=read(spec['source_data_ptr'])
 assert 0<=k<brand146.FRAME_COUNT and bytes(uc.mem_read(src,1024))==source_ims[k]
 assert bytes(uc.mem_read(spec['zst']+16,1024))==source_ims[k]
 observed.append(k)
at(spec['aniz_drawn'],sampled)
# Emulator-only MMIO observer. No writes to any device. Record only virtual addresses.
access={a:[] for a in [0x4012c59a,0x4012c780,0x4012c4b2]}
def count_mmc(uc,pc,*_):
 sp=uc.reg_read(K.UC_M68K_REG_A7)
 s=read(sp+4);n=read(sp+8)
 if pc!=0x4012c4b2:n=(n+511)//512
 access[pc].append((s,n))
for pc in access:at(pc,count_mmc)

events=[]
def hit(uc,a,*_):
 if len(events)<50:
  events.append(a)
  print('task',hex(a),'gate',read(0x4058e54c),'stack',hex(uc.reg_read(K.UC_M68K_REG_A7)),flush=True)
 if a in [0x4011ea6a,0x00180000]:raise RuntimeError('guest fault')
for a in (0x4002ed34,0x4002ed50,0x4002ee62,0x40027bdc,0x4002ee68,0x4011ea6a,0x00180000):at(a,hit)
for step in range(50):
 start,n,why=spin(m,start,10000000,pits=timers)
 assert why=='limit',why
 if step%5==4:print('window',step+1,hex(start),'gate',read(0x4058e54c),flush=True)
 if 0x4002ee68 in events and not read(0x4058e54c):break
assert 0x4002ee62 in events and 0x40027bdc in events and 0x4002ee68 in events and not read(0x4058e54c),events
assert events.index(0x4002ee62)<events.index(0x4002ee68)
print('App resumed its audio from task 6',flush=True)
# Compare at the same scheduler state as HW114. If the wake-up happened late
# in a 10M instruction slice, task 6 may not even have created the last tasks.
# A timed spin always completes a hardware timer interval. Inspect every
# deadline, because the context-switch PC is brief after the next task starts.
def reference_state():
 return (start==0x40000410 and u.reg_read(K.UC_M68K_REG_A7)==0x42440938 and
         (u.reg_read(K.UC_M68K_REG_SR)&0xff00)==0x2100 and
         all(read(a)==0 for a in range(0x4058e544,0x4058e554,4)))
elapsed=0
while not reference_state() and elapsed<80000000:
 start,n,why=spin(m,start,1,pits=timers)
 assert why=='limit' and n>0,why
 elapsed+=n
print('scheduler settled, instructions since resume window',elapsed,hex(start),hex(u.reg_read(K.UC_M68K_REG_A7)),flush=True)
from emu import snapshot
snapshot.save(m,str(TEST/'after-resume.snap'))
assert reference_state()
root=TEST.resolve();version=snapver=snapfile='149';stock=False
source=(root/'audio_irq.py').read_text()
exec(source[source.index('pc=lambda:'):source.index('valid=0')])
digest=hashlib.sha256()
frames=[]
for i in range(128):
 assert irq(i+3)=='ok'
 frames.append(bytes(u.mem_read(0x80005e60,2688)))
 digest.update(frames[-1])
(root/'app-frames.bin').write_bytes(b''.join(frames))
print('Task 6 automatic resume followed by 128 complete IRQs PASS',digest.hexdigest())

assert (root/'app-frames.bin').read_bytes()==(root.parent/'ui121'/'app-frames.bin').read_bytes()
print('startup packet match 128/128 identical')
from bench115 import e,cm
from dnfw.perc import guard as G
import bridge as tb
sh=e.sf.Frame(e.sf.image_from_sec7(pkg.dsp),TEST/'final.snap.gz',cls=cm.CSim)
for j,frame in enumerate(frames):
    packet=tb.sf.swap16(frame)
    assert packet[:2]==b'\x03\x00'
    sh.block(packet)
    assert not sh.s.pcstk and not sh.s.loopstk and not sh.s.mem.r(G.SKIPMASK)
    pkg.check(sh.s.mem,post=True)
print('Task 6 -> 128 IRQ -> 128 SHARC full frames PASS')

for pc,rows in access.items():
 hits=[(s,n) for s,n in rows if s<0x3f800 and s+n>0x36800 and n]
 print('Simulated boot MMC',hex(pc),'calls',len(rows),'in LIB',len(hits),'sample',rows[:2],flush=True)
(TEST/'boot-io.json').write_text(json.dumps(access))

print('ANIZ actual panel source',len(observed),'draws, frames',sorted(set(observed)),flush=True)
assert all(a<=b or (b<3 and a>=brand146.FRAME_COUNT-3) for a,b in zip(observed,observed[1:]))
assert len(set(observed))==brand146.FRAME_COUNT
