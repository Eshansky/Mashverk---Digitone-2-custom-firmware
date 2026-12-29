"""Drive the shipped SHARC with THRU control messages. No change to the allocator."""
from bench144 import *
from bus144 import SITE,MAIN,CACHE,META
from dnfw.sampler import machines as sm
def controls(groups,kind=5,mode=0,width=64,gain=64,volume=11000,src=4095,duplicate=False):
 words=[]
 for t in range(groups):
  words += [src,15-t*(not duplicate),gain,width,volume,volume,mode,127 if mode==0 else 56,68 if mode else 0,127,kind,0,127,0,64,0,127,0,95,0,0,0,49 if mode else 0,64]
 a=w=0x1771+groups
 for v in words:a+=v;w+=a
 return [(0xa50000|(v&0xffff))for v in [0x4b44,groups,*words,a,w]]
def test(name,t=6,fx=0,fl=0,groups=1,kind=5,mode=0,pressure=0,src=4095,**opts):
 x=runner(local127);pre=[];post=[];master=[];cost=[];skips=[];pack=[]
 def hit(s,op):
  if s.pc==SITE:pre.append(np.stack([floats(x,MAIN+256*k,64)for k in range(16)]))
  if s.pc==SITE+3:post.append(np.stack([floats(x,MAIN+256*k,64)for k in range(16)]))
  if s.pc==0x1c3082:master.append(floats(x,0x268438,64))
  if s.pc==0xbe0000 and 26<=j<44:s.icount+=pressure
 x.s.on_insn=hit;x.s.on_insn_pcs={SITE,SITE+3,0x1c3082,0xbe0000}
 for j in range(72):
  a=groups if 17<=j<56 else 0
  words=controls(a,kind,mode,src=src,**opts) if j in (17,33,45,56) else [0]
  if j==25:words=controls(1,src=32768) # self-loop
  if j==26:words=controls(2,duplicate=True)
  if j==27:words=controls(2,src=1<<14)
  if j==30:words=controls(0);words[-1]^=1
  if not groups:words=[0]
  for pg in [0,1]:
   for k,z in enumerate(words):x.mem.w(sm.TDM_RX+pg*2048+4*((k>>3)*16+8+k%8),z<<8 if j&1 else z)
  data=bytearray(packet144(t,j,16,fl,fx))
  for lane in range(16):struct.pack_into('<H',data,2650+2*lane,lane%12)
  cost.append(100*x.go(bytes(data))/P)
  assert a==x.r(META),(j,a,x.r(META))
  assert not x.r(G.BLOWN_COUNT)
  skips.append(x.r(G.SKIPMASK));pack.append([x.r(G.TAIL),x.r(G.LIMIT)])
 pre,post,master=map(np.asarray,[pre,post,master])
 assert len(pre)==len(post)==len(master)==72 and np.isfinite(master).all()
 print(name,'mean/peak %',np.round([np.mean(cost[20:53]),max(cost)],4),'skipped blocks',np.count_nonzero(skips),'master peak',abs(master).max(),'routed peak',abs(post[20:54,15]).max(),flush=True)
 if groups:
  assert all(np.array_equal(post[:17],pre[:17]) for _ in [0]) and np.array_equal(post[56:],pre[56:])
  assert not np.any(post[17:56,:12][:,[a for a in range(12)if src>>a&1]])
  assert (abs(post[17:56,15]).max()>1e-6)==bool(opts.get('volume',1))
 if not pressure:assert not max(skips)
 return pre,post,master
if __name__=='__main__':
 a=test('direct',groups=0)
 b=test('one dry return')
 print('transition max delta',abs(a[2]-b[2]).max())
 assert np.array_equal(a[2],b[2])
 c=test('four parallel returns',groups=4)
 for k in range(12,16):assert np.array_equal(c[1][17:56,k],b[1][17:56,15])
 for k,db in [(0,-24),(127,12)]:
  d=test('gain '+str(k),gain=k)
  assert np.allclose(d[1][17:56,15],b[1][17:56,15]*10**(db/20),atol=1e-6)
 d=test('mono',width=0)
 assert np.array_equal(d[1][17:56,15,:32],d[1][17:56,15,32:])
 test('mute',volume=0)
 test('compressor under cost pressure',groups=4,kind=8,pressure=140000)
 test('4x compressor OP-4 16 voices',groups=4,kind=8)
 test('4x ACID + COMP OP-4 16 voices',groups=4,kind=8,mode=10)
 test('16 OP-4 and 4 ACID + COMP, active inserts',groups=4,kind=8,mode=10,fx=0x6000,fl=10)
 print('PASS neutral switching, parallel routing, gain, mute and width')
