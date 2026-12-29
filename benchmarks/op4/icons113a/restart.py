import bankemu as em
from bridge import *
from dnfw.perc import guard as G
import wave
def dry_restart(files):
 d=em.Disk();em.mark(d)
 pre=em.Emu(d)
 assert pre.boot()[:2]==(4,2)
 for j,x in enumerate(files):
  upload(pre,x,('/%02d\0'%(j+1)).encode())
 ops=len(d.w)
 del pre
 em.gc.collect()
 g=em.Emu(d)
 assert g.mem(em.BANK,em.CAP)==bytes(em.CAP)
 m=new();s=m.s;m.block(frame(0).to_bytes())
 assert s.mem.r(COUNT)==0
 for j in range(56000):
  if j%6==0:g.tick()
  sync(g,s,j&1,8 if j%4<2 else 0)
  if g.rd(g.symbols['ready_count'])==len(files) and g.rd(g.symbols['phase'])==2:break
 assert len(d.w)==ops and s.mem.r(COUNT)==len(files) and g.rd(g.symbols['ready_count'])==len(files)
 assert g.rd(g.symbols['phase'])==2 and g.seq==0 and not g.sent and not g.fwd
 print('Autoload without MIDI, new CPUs, zero RAM, storage writes 0, ticks',j//6+1,'TDM blocks',j+1)
 pcm=[]
 for n,x in enumerate(files):
  a=np.frombuffer(x[64:],dtype='>i2').astype('f')/32768
  assert s.mem.r(DIR+n*4)==len(a)
  b=as_float([s.mem.r(RAM+n*0x100000+4*k) for k in range(len(a))])
  assert np.array_equal(a,b)
  pcm.append(a)
 print(len(pcm),'SHARC DDR slots, all samples identical after restart PASS')
 return g,m,s,pcm
if __name__=='__main__' and '64' in sys.argv:
 files=[]
 for i in range(64):
  x=fixture(64+2*(68+i))
  files.append(x[:64]+bytes((c+3*i)%256 for c in x[64:]))
 g,m,s,samples=dry_restart(files)
 src=(W/'slots64.py').read_text()
 exec(src[src.index('vis,out=monitor'):src.index("print('64 CF")])
 print('All 64 slots, both heads, 128 codes each, after restart PASS')
elif __name__=='__main__':
 g,m,s,(a,b,c)=dry_restart([orig(),fixture(64+226),fixture(66)])
 src=(W/'play.py').read_text()
 exec(src[src.index('def step('):src.index('assert not np.any(step(ini,True)')])
 exec(src[src.index('vis,out=monitor(m)',src.index('c=transfer')):])
