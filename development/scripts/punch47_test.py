from ana_test import *
import ana_test as an,drum_layout as dr,sys,wave
root=Path('../builds/HW47')
old=sharcldr.LoadedMemory.from_stream(Path('../backups/pre-hw47/op4.bin').read_bytes())
orig=h.set_mnm
def run(t,m,v,n):
 an.mem=m
 w.slots=dr.slots[:len(v)];w.raw=dr.raw
 def controls(ty,p):
  orig(6,p);h.mem.put(M.FRAME+148,t)
 h.set_mnm=controls
 x,c=play(m,v,n)
 assert 0<max(map(abs,x))<1
 return x
new=dr.defaults[0].copy()
prev=new[:16];prev[4]=40
def rms(x):return math.sqrt(sum(s*s for s in x)/len(x))
job=sys.argv[1]
if job=='check':
 for t in (11,12):
  v=dr.defaults[dr.types.index(t)]
  assert run(t,old,v,12)==run(t,mem,v,12)
  print(t,'unchanged',flush=True)
 x=run(5,old,prev,24)
 y=run(5,mem,prev+[0,51,0,0,2,68,0,74],24)
 assert x==y,max(abs(a-b) for a,b in zip(x,y))
 print('HW46 bypass PASS',flush=True)
 clips=[run(5,mem,new[:20]+[k]+new[21:],8) for k in range(4)]
 assert len(set(map(tuple,clips)))==4
 for k in [0,1,2,3]:
  v=new.copy();v[20]=k;v[12]=0
  z=run(5,mem,v,5)
  if not k:ref=z
  else:assert z==ref
 print('CTYP PASS')
elif job in ['46','47']:
 x=run(5,old if job=='46' else mem,prev if job=='46' else new,480)
 print(job,max(map(abs,x)),[rms(x[i*48:j*48]) for i,j in [(0,2),(2,25),(25,100),(100,320)]],rms(x))
 (root/('checks/k'+job+'.f32')).write_bytes(struct.pack('<%df'%len(x),*x))
else:
 def read(n):return struct.unpack('<15360f',(root/('checks/k'+n+'.f32')).read_bytes())
 a,b=read('46'),read('47')
 def hit(x):
  g=min(rms(a),rms(b))/rms(x)
  return [round(30000*g*s*min(1,(len(x)-1-i)/480)) for i,s in enumerate(x)]+[0]*8640
 with wave.open(str(root/'KICK-46-47.wav'),'wb') as wav:
  wav.setparams((1,2,48000,0,'NONE','NONE'))
  for x in [a,a,b,b,a,b,a,b]:wav.writeframes(struct.pack('<24000h',*hit(x)))
