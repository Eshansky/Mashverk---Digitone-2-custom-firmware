"""Optional A/B/C for the WAVEFOLD idea, separated from the HW143 ship image."""
from pathlib import Path
exec(Path(__file__).with_name('feedback141.py').read_text().split('for n in (1,16):')[0])
from dnfw.perc import program as pr
from kernel import sw
import wave
def demo(fw):
 x=Run(fw);put(x.x,0,tone())
 start=sw(ins.FOLD);end=0xbed4d3
 out=[];count=0
 phase=np.arange(32*2100)*np.pi*2*110/48000
 inp=np.float32((np.sin(phase)+.21*np.sin(3*phase)+.1*np.sin(4*phase))*.34*np.exp(-1.8*phase/(np.pi*2*110)))
 inp=inp.reshape(-1,32).view('u4')
 def tap(s,insn):
  nonlocal count
  a=s.mem.r(pr.BUFFERS)
  if s.pc==start:
   if count>=32:
    for k,w in enumerate(inp[count-32]):s.mem.w(a+4*k,int(w))
   else:
    for k in range(32):s.mem.w(a+4*k,0)
   count+=1
  if s.pc==end:out.append(floats(x,a))
 x.s.on_insn=tap;x.s.on_insn_pcs={start,end}
 knobs=[68,64,76,116,0,64,45,127]
 for j in range(1930):
  b=min(63,j)
  f=e.frame(b,n=1,note=45,trig=False);f.header(148,0,18)
  for k,v in zip(ly.slots,ly.initial):f.param(0,k,int(v*256))
  f.put(298,0x6000 | ((j%8)<<9) |knobs[(j+7)%8])
  if j==1:f.trigger(0,masks=(34,38))
  x.go(setup(f,b).to_bytes())
  assert not x.r(G.SKIPMASK) and not x.r(G.BLOWN_COUNT)
 assert len(out)==count and count>1900,(len(out),count)
 a=np.concatenate(out[32:1907]);assert np.isfinite(a).all() and np.std(a)>0
 print('audio',len(a),'rms',round(np.std(a),4),'peak',abs(a).max())
 edges=np.sin(np.linspace(0,np.pi/2,960))**2
 a[:960]*=edges;a[-960:]*=edges[::-1]
 return a
a=demo(local127);b=demo(make(.8,8000));c=demo(make(.8,800))
print('rms diff',np.std(a-b),np.std(b-c))
assert min(np.std(a-b),np.std(b-c))>0.001
v=np.concatenate([np.r_[z,np.zeros(9000)]for z in (a,b,c)])
path=top/'LAB-WAVEFOLD.wav'
with wave.open(str(path),'wb') as w:
 w.setparams((1,2,48000,0,'NONE','not compressed'))
 w.writeframes(np.rint(21500*v/np.max(abs(v))).astype('<i2').tobytes())
print('PASS WAVEFOLD LAB',hashlib.sha256(path.read_bytes()).hexdigest())
