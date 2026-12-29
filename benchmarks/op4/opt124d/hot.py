from headroom import *
def hot(what,n,ins=7,length=66):
 z=Run(mod);b=0x200de000
 for j in range(length):
  v=[0 if j%16<8 else 9,126,0,127,0,125,44,120] if ins==7 else [76,64,45,99,4,127,8,127]
  pkt=patched(what,j,ins,10,n=n,v=v,trig=j%16==1)
  try:
   cost=z.go(pkt)
  except AssertionError:print('exceeds 100',j);break
  if j<=8 or j%8 in (7,0,1):
   mm=[(pc,t) for pc,t in trace() if pc in (0xbe1037,0xbe8554)]
   voice=sum(t-s for (_,s),(_,t) in zip(mm[::2],mm[1::2]))
   print(what,j,round(cost*100/P,2),len(mm)//2,voice,cost-voice,'slot',*[z.r(b+4*k)for k in (22,23,24,31)],'lat',tc.lib.hits114(4),tc.lib.hits114(5))
if __name__=='__main__':
 for kind in ('wave','stress','all'):hot(kind,16)
