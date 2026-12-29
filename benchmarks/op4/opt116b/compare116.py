from bench115 import *
import candidate115 as base
home=Path(__file__).resolve().parent
code=(home/'final7.bin').read_bytes()
newimg=e.sf.image_from_sec7(code)
def chosen():
 return e.sf.Frame(newimg,home/'final.snap.gz' if os.getenv('BOOT116') else base.p/'final.snap.gz',cls=cm.CSim)
if __name__=='__main__':
 from pathcost import profile
 profile(chosen,code)
 for t in (16,17):
  for d in (None,default):
   a,b=new(),chosen(); x,y=capture(a),capture(b)
   hist=[]
   for j in range(36):
    pkt=packet(t,j,16,fx=d)
    hist.append([cycles(meter(z,pkt)) for z in (a,b)])
    try:verify(a,b,x,y)
    except:
     for z in (a,b):
      print(t,d,j,np.abs(e.as_float(e.allout(z)[1][0])).max(),hex(z.s.mem.r(G.SKIPMASK)))
     raise
   print(t, bool(d),'cycles',np.mean(hist[-16:],axis=0),'PASS',flush=True)
