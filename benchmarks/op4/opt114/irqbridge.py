"""Cold boot + HW114 virtual +Drive -> CF audio IRQ -> emulated DMA -> full DSP block -> telemetry -> ready flag."""
from pathlib import Path
import sys,json,wave
from test_rx import Rig,upload,be,fixture
from emu import snapshot
import bridge as tb
import numpy as np
root=Path(__file__).resolve().parent
assert 'UI boot PASS' in (root/'zero.log').read_text() and (root/'stage/SHA256SUMS').read_text().split()[0] in (root/'zero.log').read_text()
sys.argv[:]=['irq','114']
import bankemu as em
d=em.Disk();em.mark(d)
class Cold(em.Emu):
 def __init__(self):
  self.media=d
  em.Rig.__init__(self,root/'114.snap')
g=Cold()
src=(root/'audio_irq.py').read_text().split('valid=0')[0]
src=src.replace("m,_,saved=snapshot.restore(str(root/(snapfile+'.snap')))","m=g.machine").replace("m.install_isa_patches_scoped(target,0x40000400)","")
exec(compile(src,'irq','exec'))
assert irq(0)=='idle'
resume()
envs=json.loads((root.parent/'icons113a/cf/hw41/symbols.json').read_text())
for at in range(0x4e6df000,0x4e6e2000,4096):m.ensure(at)
ctx=u.context_save()
with wave.open(str(root.parent/'twin-lab/TWIN-TEST.wav'),'rb') as f:
 pcm=np.frombuffer(f.readframes(f.getnframes()),'<i2')
 raw=pcm.astype('>i2').tobytes()
pre=em.Emu(d);assert pre.boot()[:2]==(4,2)
upload(pre,fixture(64+len(raw))[:64]+raw,b'/TWIN-TEST\0')
del pre
nwr=len(d.w)
for _ in range(66):g.tick()
assert g.rd(g.symbols['phase'])==2 and g.rd(g.bss+64*76)==1 and not g.seq and len(d.w)==nwr
nrd=len(d.r)
print('Restored from virtual card into fresh RAM. No activation or MIDI on restart.')
u.context_restore(ctx)
halves=[]
def tap(uc,pc,size,d):halves.append(read(sp()+4))
u.hook_add(UC_HOOK_CODE,tap,begin=envs['smp_tdm'],end=envs['smp_tdm'])
from sharc114 import new114
sh=new114();sd=sh.s.mem
payloads=[];rx=bytes(2048)
for j in range(350):
 for h in [0,1]:u.mem_write(0x4e6df100+h*2048,rx)
 cnt=len(halves);assert irq(j+3)=='ok'
 assert len(halves)==cnt+1,(j,halves[-1:])
 h=halves[-1];assert h in (0,1)
 data=np.frombuffer(g.mem(0x4e6e0100+h*2048,2048),dtype='>u4')
 if data[8]==0xa56a71:payloads.append(int(data[9])&65535)
 # Model slot wires only. The destination core owns its own DMA page selection.
 for ph in [0,1]:
  for r in range(32):
   for k in range(16*r+8,16*r+16):
    sd.w(tb.SM.TDM_RX+ph*2048+4*k,(int(data[k])<<8)&0xffffffff)
 # Real CF control frame, unrelated default kit.
 control=tb.sf.swap16(g.mem(0x80005e60,2688))
 sh.block(control)
 page=(sd.r(tb.SM.TDM_PAGE)&1)
 # Find the live page that matched this block if the scheduler already swapped it.
 a=tb.SM.TDM_TX
 txs=[np.asarray([sd.r(a+2048*q+4*k) for k in range(512)],dtype='>u4') for q in range(2)]
 tx=max(txs,key=lambda x:(int(x[16*28+14])>>8)&65535)
 rx=tx.tobytes()
 if j<4:print(j,h,page,hex(int(data[8])),sd.r(tb.LAST),hex(int(tx[14])),read(g.symbols['ready_count']))
 if read(g.symbols['ready_count'])==1:break
assert read(g.symbols['ready_count'])==1,(j,halves[:8],payloads[:10],sd.r(tb.COUNT),sd.r(tb.LAST))
assert sorted(set(payloads))==list(range(1,50))
assert not g.disk and nrd==len(d.r) and nwr==len(d.w)
print('TWIN-TEST via 191, complete DSP block, link and acknowledgement',j+1,'IRQs',len(payloads),'packets',set(halves),'PASS')
vis,out=tb.monitor(sh)
vals=[]
for k in range(376):
 vis.clear();out.clear()
 sh.block(tb.frame(k,trig=k==0).to_bytes());assert len(out)==1
 vals.append(out[0][1])
a=np.concatenate(vals)
assert np.array_equal(a[:12000],pcm.astype('f')/32768) and not any(a[12000:])
print('12000 original samples bit-exact after real interrupt path and modelled TDM. No MMC calls in audio IRQ. PASS')
