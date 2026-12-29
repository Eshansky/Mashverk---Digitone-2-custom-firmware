"""16 voices in pairs on 8 tracks. Compare the actual DSP output to a fresh run with knob settings."""
from test144 import *
from live105 import initialize
import lanes146 as l
from transmit146 import applyfx,targets
import sys
mode=sys.argv[1]
if mode=='compare':
 with np.load(y/'direct146.npz') as ref,np.load(y/'locked146.npz') as act:
  for name in ('wire','audio','stem'):
   assert np.array_equal(ref[name],act[name]),(name,np.max(np.abs(ref[name]-act[name])))
   print('PASS',name,act[name].shape,hashlib.sha256(act[name].tobytes()).hexdigest())
 print('PASS all 57 controls, stock oscillators, all 8 inserts, 2 voices per track, exact PCM at mix taps')
 sys.exit()
initialize()
ms=(0,1,2,3,4,6,7,8)
l.tab=0x41404000;l.tmp=0x41410000;l.back=0x41420000
l.clear(l.tab);l.use(l.tab)
def steps(m,j):
 for k,(slot,v) in targets(m).items():
  if not j:yield k,slot,v
  elif k in ([4] if m in (0,7) else [1] if m==1 else [4,5] if m==3 else []):yield k,slot,1-v
  elif not m and k==7:yield k,slot,7
  elif m==1 and not k:yield k,slot,126-v
  else:yield k,slot,127-v
for t,m in enumerate(ms):
 call(env['select97'],snd(t),0,m)
 if m==0:
  for i,z in enumerate((0xf08a,0x0eaf,0xfbbb,0xfff0)):call(env['ext_set'],snd(t),i+16,z)
 for p0 in range(2):
  for k,slot,v in steps(m,p0):assert l.setlane(t,p0,k+2,(m<<8)|v)
for i in range(16):
 put(0x80005308+4*i,i%8);put(0x800052a8+4*i,snd(i%8))
l.save()
x=runner(local127);wire=[];audio=[];stem=[];cost=[]
def observe(s,op):
 if s.pc==0x1c3082:audio.append(b.floats(x,0x268438,64))
 if s.pc==SITE:stem.append(np.stack([b.floats(x,MAIN+256*t,64) for t in range(8)]))
x.s.on_insn=observe;x.s.on_insn_pcs={0x1c3082,SITE}
base=[row(snd(t)) for t in range(8)]
for j in range(128):
 if j%32==0:
  step=(j//32)%2
  for t,m in enumerate(ms):
   if mode=='direct':
    for k,slot,v in steps(m,step):val(t,slot,v-63 if slot==117 else v)
   else:
    for voiceid in (t,t+8):assert applyfx(t,step,True,voiceid)==sum(1<<k for k in targets(m))
 frame=np.frombuffer(packet144(1,j,16),dtype='<u2').astype('>u2')
 frame[1325:1341]=np.arange(16)%8
 u.mem_write(FR136,frame.tobytes());call(env['env_tick'])
 out=np.frombuffer(u.mem_read(FR136,2688),dtype='>u2')
 wire.append(out)
 cost.append(x.go(out.astype('<u2').tobytes())*100/P)
 assert not x.r(b.G.BLOWN_COUNT) and not x.r(b.G.SKIPMASK)
if mode=='locked':assert base==[row(snd(t)) for t in range(8)]
assert len(stem)==len(audio)==128 and np.isfinite(audio).all() and np.isfinite(stem).all()
peak=np.max(np.abs(stem),axis=(0,2))
print(mode,'tracks',peak,'master',np.max(np.abs(audio)))
assert all(peak>0) and np.max(np.abs(audio))>0
np.savez(y/(mode+'146.npz'),wire=wire,audio=audio,stem=stem)
print('PASS',mode,'128 blocks. SHARC mean and peak %',round(float(np.mean(cost)),3),round(float(max(cost)),3),'SKIPS',x.r(b.G.SKIPS))
