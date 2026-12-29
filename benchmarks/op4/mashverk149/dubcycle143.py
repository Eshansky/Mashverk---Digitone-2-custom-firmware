"""Feed actual ColdFire insert control packets into the running SHARC. No external audio."""
from live105 import *
from profile143 import Run,local127,e,FR,df,dr,G,setup,floats,np
from kernel import sw
from dnfw.firmware.load import load
assert load(file.read_bytes()).container.find(7).unpack()==local127.dsp
initialize()
controls=[(127,127,52),(127,127,0),(100,127,52),(127,64,52)]
for lane,(fb,mix,sat) in enumerate(controls):
 call(env['select97'],snd(lane),0,7)
 for k,v in enumerate([4,fb,39,93,0,sat,0,mix]):val(lane,120+k,v)
packets=[]
for j in range(8):
 v=transmit()[:len(controls)]
 packets.append(v)
 assert all((z&0xf080)==0x6080 for z in v),v
print(np.array(packets))
x=Run(local127);entry=sw(0x2009d400);end=0xbed4d3
data=[[] for c in controls];current=[];peak=0
def hook(s,ins):
 if s.pc==entry:
  l=(s.I[2]-0x200de000)//256
  ptr=s.I[4];current.append((l,ptr))
  for k in range(32):s.mem.w(ptr+k*4,0x3d000000 if j==32 and not k else 0)
 if s.pc==end and current:
  l,ptr=current.pop();data[l].append(floats(x,ptr))
x.s.on_insn=hook;x.s.on_insn_pcs={entry,end}
for j in range(2112):
 n=min(j,63)
 f=e.frame(n,n=len(controls),note=57,trig=False)
 for l,w in enumerate(packets[j%8]):
  f.header(FR.MACHINE,l,21)
  for k,v in zip(dr.slots,df[21]):f.param(l,k,v*256)
  if j==1:f.trigger(l,masks=(34,38))
  f.put(298+146*l,w)
 peak=max(peak,x.go(setup(f,n).to_bytes())*.00015)
 assert not current and not (x.r(G.SKIPMASK)|x.r(G.BLOWN_COUNT)|x.r(G.SKIPS))
 if j==31:data=[[]for c in controls]
for l,c in enumerate(controls):
 wave=np.concatenate(data[l])
 print('FDBK MIX SAT',c,'samples',len(wave),'delay',x.r(0x200de000+256*l+4*31),'direct',wave[0],'peak',max(abs(wave)),'tail',np.std(wave[-4096:]),flush=True)
 assert np.isfinite(wave).all() and len(wave)==2080*32 and np.max(abs(wave))<.6
 if c[1]==127:assert abs(wave[0])<1e-6
 else:assert abs(wave[0]-.03125*(1-64/127))<.001
 if c[0]==127:assert np.std(wave[-4096:])>.01
 else:assert np.std(wave[-4096:])<.0001
print('PASS DUB, stability after DDR wrap, peak load',peak)
