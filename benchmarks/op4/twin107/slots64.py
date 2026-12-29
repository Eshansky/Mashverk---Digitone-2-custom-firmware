from bridge import *
g=init();m=new();s=m.s;m.block(frame(0).to_bytes())
samples=[]
for k in range(64):
 data=fixture(64+2*(68+k))
 pcm=bytes((c+3*k)%256 for c in data[64:])
 samples.append(transfer(g,s,data[:64]+pcm,'short%02d'%(k+1)))
vis,out=monitor(m)
for offset in range(0,128,16):
 for layer in [0,1]:
  params=[]
  for t in range(16):
   par=ini.copy();par[1+4*layer]=offset+t;par[6]=127*layer;params.append(par)
  vis.clear();out.clear()
  m.block(frame(0,params,n=16,trig=True).to_bytes())
  assert len(out)==len(vis)==16
  for w,o in zip(vis,out):
   code=w[1]+offset
   ref=samples[code-64] if code>=64 else samples[63-code][::-1]
   assert np.array_equal(ref[:32],o[1]),(code,layer,o[1][:8],ref[:8])
print('64 CF uploads to 64 DDR slots. Both playback heads x 128 slot/direction codes. Repeated simultaneous 16-voice triggers. PASS')
