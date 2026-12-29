"""Stock machine through a Wavefold insert. Compare sample values across three runs."""
from test144 import *
import lanes146 as l
from transmit146 import applyfx
from live105 import initialize
def check146(mode):
 initialize()
 l.tab=0x41404000;l.tmp=0x41410000;l.back=0x41420000
 l.clear(l.tab);l.use(l.tab)
 put(0x80005308,0)
 call(env['select97'],snd(0),0,6)
 val(0,120,95);val(0,127,127 if mode=='direct' else 0)
 assert l.setlane(0,3,9,0x67f)
 l.save()
 assert applyfx(0,3 if mode=='locked' else 4)==(128 if mode=='locked' else 0)
 x=runner(local127)
 cpu=[];pcm=[];src=[];wire=[]
 def sample(s,op):
  if s.pc==SITE:src.append(b.floats(x,MAIN,64))
  if s.pc==0x1c3082:pcm.append(b.floats(x,0x268438,64))
 x.s.on_insn=sample;x.s.on_insn_pcs={SITE,0x1c3082}
 for j in range(48):
  frame=np.frombuffer(packet144(1,j,1),dtype='<u2').astype('>u2')
  u.mem_write(FR136,frame.tobytes());call(env['env_tick'])
  out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
  wire.append(int(out[149]))
  cpu.append(x.go(out.astype('<u2').tobytes())*100/P)
  assert not x.r(b.G.BLOWN_COUNT) and not x.r(b.G.SKIPMASK)
 a=np.array(pcm);d=np.array(src)
 assert len(a)==len(d)==48 and np.isfinite(a).all() and np.isfinite(d).all()
 print(mode,'peak out',np.max(abs(a)),'peak track',np.max(abs(d)),'peak model %',round(max(cpu),2),'wire',wire[:8])
 return a,d,wire
print((y/'stage/SHA256SUMS').read_text().strip())
a,b0,w=check146('dry')
c,d,r=check146('direct')
e1,f,v=check146('locked')
print('max error',abs(c-e1).max(),abs(d-f).max(),'delta dry',abs(a-c).max(),abs(b0-d).max())
assert abs(a-c).max()>1e-6 and abs(b0-d).max()>1e-6
assert np.array_equal(c,e1) and np.array_equal(d,f)
print('PASS Wavefold MIX locked, direct track and master sample identity, audible path changed from dry, no skips')
