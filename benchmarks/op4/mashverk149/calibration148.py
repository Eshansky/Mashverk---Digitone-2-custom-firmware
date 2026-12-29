from scene148 import *
for pan,level,vol in [(64,100,110),(64,127,127),(0,100,110),(19,100,110),(64,70,110),(64,100,50)]:
 x=runner(local127);a=[]
 def tap(s,op):
  if s.pc==HOOK+3:a.append([b.floats(x,v,64) for v in fxinput])
  if s.pc==SITE:a[-1].append(b.floats(x,MAIN,64))
 x.s.on_insn=tap;x.s.on_insn_pcs={HOOK+3,SITE}
 for j in range(110):
  f=np.frombuffer(packet144(18,j,1),dtype='<u2').copy()
  if j==0:print('default',int(f[58]),int(f[84+90]),int(f[84+89]))
  f[58]=level*256;f[84+89]=pan*256;f[84+90]=vol*256
  f[84+86:84+89]=127*256
  x.go(f.tobytes())
 y1=np.array(a)[60:].reshape(-1,4,2,32)
 rms=np.sqrt((y1**2).mean(axis=(0,3)))
 print(pan,level,vol,'rms',rms.round(7).tolist(),'ratio',(rms[:3]/np.maximum(rms[3],1e-15)).round(6).tolist())
