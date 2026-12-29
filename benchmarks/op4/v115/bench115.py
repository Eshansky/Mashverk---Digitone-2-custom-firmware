from vtest import *
import json
p=Path(__file__).parent
im=e.sf.image_from_sec7((p/'final7.bin').read_bytes())
def new():return e.sf.Frame(im,p/'final.snap.gz',cls=cm.CSim)
default=[43,56,127,127,73,65,85,127]
if __name__=='__main__':
 res={}
 for k in [16,17]:
  for n,q in ((1,None),(8,None),(16,None),(1,default),(8,default),(16,default)):
   a=new();c=[];s=0;mx=0;seen=set()
   for j in range(96):
    f,r,sk=render(a,k,j,n,fx=q)
    c.append(r);s|=sk
    seen.update(np.where(np.any(f,axis=1))[0].tolist());mx=max(mx,np.max(abs(f)))
   print('test',k,n, bool(q),'load avg, peak%, skips, voices, peak',round(np.mean(c[32:])*1.5e-4,2),round(max(c)*1.5e-4,2),s,len(seen),mx,hex(a.s.mem.r(0x200de000)),flush=True)
   res[str((k,n,bool(q)))]=c
   assert seen==set(range(n)) and (not q or a.s.mem.r(0x200de000)&0xf000==0x5000)
 a,b=new114(cm.CSim),new()
 hist=[]
 for j in range(96):
  raw=make(16,'setFX',j,a)
  l=meter(a,raw);r=meter(b,raw)
  hist.append([cycles(l),cycles(r),*l,*r])
 print('FX comparison',np.mean(hist[32:],axis=0).round(1),flush=True)
 res['compare']=hist
 (p/'loads.json').write_text(json.dumps(res))
