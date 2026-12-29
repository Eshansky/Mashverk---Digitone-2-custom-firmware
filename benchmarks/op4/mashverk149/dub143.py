from profile143 import *
import struct
def echo(fw,count=36):
 x=Run(fw);a=sw(0x2009d400);end=0xbed4d3
 controls=[(0,0,127,0,0),(90,0,127,0,0),(119,0,127,0,0),(127,0,127,0,0),(127,39,93,52,22),(127,39,93,0,0),(127,39,93,127,0),(127,0,127,127,127)]
 n=len(controls);data=[[] for _ in controls];current=[];peaks=[]
 def hook(s,ins):
  if s.pc==a:
   j=(s.I[2]-0x200de000)//256
   assert 0<=j<n,(j,hex(s.I[2]))
   ptr=s.I[4];current.append((j,ptr))
   for k in range(32):s.mem.w(ptr+k*4,0x3e000000 if b==24 and not k else 0)
  elif s.pc==end and current:
   j,ptr=current.pop();data[j].append(floats(x,ptr))
 x.s.on_insn=hook;x.s.on_insn_pcs={a,end}
 for b in range(24+count*8):
  j=min(b,63);f=e.frame(j,n=n,note=57,trig=False)
  for l,(fb,hp,lp,sat,duck) in enumerate(controls):
   f.header(FR.MACHINE,l,21)
   for k,v in zip(dr.slots,df[21]):f.param(l,k,v*256)
   if b==1:f.trigger(l,masks=(34,38))
   v=[64,fb,hp,lp,0,sat,duck,127]
   f.put(298+146*l,0x6080|((b%8)<<9)|v[(b+7)%8])
  peaks.append(x.go(setup(f,j).to_bytes())*.00015)
  assert not x.r(G.SKIPMASK) and not current
  if b==23:print('pre',list(map(len,data)),hex(x.r(0x200de000)));assert all(len(k)>0 for k in data);data=[[]for _ in controls]
 print('256 samples at 48kHz, gain, direct ratio, peaks of returns 1 2 4 8 16 32, max load',max(peaks))
 for l,params in enumerate(controls):
  sig=np.concatenate(data[l]).reshape(-1,256);assert sig.shape==(count,256) and np.isfinite(sig).all()
  v=floats(x,0x200de000+256*l,38)
  print(params,round(float(v[32]),5),round(float(sig[0,0])/.125,5),np.round(abs(sig).max(axis=1)[[1,2,4,8,16,32]],6))
 return data
if __name__=='__main__':
 print('HW143',sha256(local127.dsp).hexdigest());echo(local127)
