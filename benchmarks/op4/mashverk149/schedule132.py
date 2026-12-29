"""Run both CPUs at a fixed poll cadence. No elapsed workstation time used for audio timing."""
from fixture130 import *
import time
from pathlib import Path
exec(Path(__file__).with_name('full131.py').read_text().split('g=Unit(d)')[0].split('import time')[1])
def kit(g,rows,base=0x4210c08c):
 b=bytearray(52+1163*16)
 for t,(typ,x,y) in enumerate(rows):
  at=52+t*1163;b[at+222]=typ
  b[at+20+2*35]=x;b[at+20+2*(41 if typ==15 else 52)]=y
 g.u.mem_write(base,bytes(b));g.wr(0x800052a0,base)
def ready(x,s):
 return x.s.mem.r(e.DIR+s*4 if s<64 else 0x200e8c00+(s-64)*8)!=0
def go(v,cadence,switch=False):
 rig.ROOT=p if v==135 else p.parent/'wt132'
 rig.CANDIDATE=rig.ROOT/f'stage/DN2-HW{v}-OS1.11.syx'
 ui.update(json.loads((rig.ROOT/'cf/hw41/symbols.json').read_text()))
 g=Unit(d);x=new()
 if v==132:
  from bench127 import cm
  x=e.sf.Frame(e.sf.image_from_sec7((rig.ROOT/'final7.bin').read_bytes()),rig.ROOT/'final.snap.gz',cls=cm.CSim)
 kit(g,[(15,127,1),(18,74,51)]+[(0,3,8)]*12+[(15,0,126),(18,51,74)])
 want=[62,63,64+51,64+74];seen=[];done=None;change=None
 for j in range(90000):
  if j%cadence==0:
   g.tick()
   if v==135 and done and not checked:
    m=g.ask(124,b'CY128KIT')
    assert m==b'\x01CY132KIT'+be(0,0xc0000000,0,1<<19,1<<10,0)*2,m
    print(v,'read-only kit ready status',j/1500)
    checked=True
   if g.rd(g.symbols['cy']+196608+512)==6:break
  if g.mem(g.symbols['dirty109'],8)!=bytes(8) or g.rd(g.symbols['wt_job'])==1:
   sync(g,x.s,j&1)
   if g.rd(g.symbols['active109'])==0:
    for k in range(139):
     if k not in seen and ready(x,k):seen.append(k)
    if len(seen)<=6:print(v,'ready',seen,'seconds',round((1+j)/1500,3))
    if done is None and set(want)<=set(seen):
     done=j+1
     if v==135:
      assert set(seen[:4])==set(want),seen
      checked=False
     print(v,'initial kit ready',done/1500)
    if switch and change is None and len(seen)>=10:
     change=j+1;kit(g,[(18,73,72),(15,124,2)],0x4220c000)
     print('alternate kit requested',change/1500)
    if change and change>0 and all(ready(x,k) for k in [64+72,64+73,60,61]):
     print('alternate kit ready after', (j+1-change)/1500,seen[10:18])
     assert j+1-change<2600;change=-1
 else:raise AssertionError('stalled')
 assert done and (not switch or change==-1)
 assert len(seen)==139 and d.counts()==(0,0)
 assert g.status()[4:9]==(75,0,0,0,3) and g.rd(g.symbols['ready_count'])==64
 for k,(tag,pcm) in enumerate(raw):check(x,k,int(tag[6:11]),pcm)
 for k in range(64):
  src=em.fixture(113488+(48 if k==63 else 0))
  s=np.frombuffer(src[64:],'>i2').astype('f')/32768
  a=np.fromiter((x.s.mem.r(e.RAM+1048576*k+4*o)for o in range(len(s))),dtype='<u4').view('<f4')
  assert np.array_equal(a,s)
 print(v,'poll frames',cadence,'all ready',j/1500,'PASS PCM and read-only')
if __name__=='__main__':go(135,30,True);go(132,30)
