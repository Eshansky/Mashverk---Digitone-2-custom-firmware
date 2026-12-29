from test_rx import Rig,upload,orig,fixture
from rig import K,ROOT as W,SENT,STACK,be,CANDIDATE,load
import sys,struct,json,hashlib
from pathlib import Path
import numpy as np
from engine import TPC,RPC,TEMP,DIR,COUNT,LAST,OFF,RAM,D,SM,dr,live,fast81
fw=load(CANDIDATE.read_bytes())
raw=fw.container.find(7).unpack()
import os
if os.getenv('PREVIEW'):raw=(W.parent/'icons113a/cf/op4.bin').read_bytes()
else:assert raw==(W.parent/'icons113a/cf/op4.bin').read_bytes()
src=(W.parent/'insert-lab/slots.py').read_text()
exec(src[src.index('import numpy as np'):src.index('def transport()')])
ret=int((W/'ret').read_text(),16)
image=sf.image_from_sec7(raw)
def new():return sf.Frame(image,W/'c-113a-main.snap.gz',cls=simc.CSim)
C=live.layout(sin=fast81.SINE).C
sy=json.loads((W.parent/'icons113a/cf/hw41/symbols.json').read_text())
def init():
 g=Rig();g.u.mem_map(0x4e6df000,0x3000);return g
def call(g,addr,*args):
 u=g.u;u.mem_write(STACK,be(SENT,*args))
 u.reg_write(K.UC_M68K_REG_SR,0x2000)
 u.reg_write(K.UC_M68K_REG_A7,STACK)
 try:u.emu_start(addr,SENT,count=100000)
 except Exception: print('CF error',hex(u.reg_read(K.UC_M68K_REG_PC)));raise
 assert u.reg_read(K.UC_M68K_REG_PC)==SENT and u.reg_read(K.UC_M68K_REG_A7)==STACK+4
def sync(g,s,h,sh=8,corrupt=False):
 mem=s.mem
 pg=mem.r(SM.TDM_PAGE)&1
 tx=0x4e6e0100+h*2048
 rx=0x4e6df100+h*2048
 reply=[mem.r(SM.TDM_TX+2048*pg+4*(16*(j>>1)+14+j%2)) for j in range(64)]
 for j,word in enumerate(reply):g.wr(rx+4*(16*(j>>1)+14+j%2),word>>(8-sh))
 g.u.mem_write(tx,bytes(2048));call(g,sy['smp_tdm'],h)
 data=np.frombuffer(g.mem(tx,2048),dtype='>u4')
 pg=h;mem.w(SM.TDM_PAGE,pg)
 for j in range(32):
  for k in range(j*16+8,j*16+16):mem.w(SM.TDM_RX+pg*2048+4*k,(int(data[k])<<sh)&0xffffffff)
 if corrupt:mem.w(SM.TDM_RX+pg*2048+4*41,0)
 s.pc=D.SMP_SW
 before=s.icount
 res=s.run(max_insns=40000,until={D.PING_SW})
 assert res=='until',(res,hex(s.pc))
 return s.icount-before
def transfer(g,s,x,name,bad=False):
 n=s.mem.r(COUNT)
 upload(g,x,('/'+name+'\0').encode())
 pcm=np.frombuffer(x[64:],dtype='>i2').astype('f')/32768
 before=s.mem.r(LAST)
 dur=[]
 for j in range(64+len(pcm)//22):
  dur.append(sync(g,s,j&1,8 if j%4<2 else 0,bad and j==0))
  if bad and j<=7: assert s.mem.r(LAST)==before and s.mem.r(COUNT)==n
  if s.mem.r(COUNT)==n:assert not s.mem.r(DIR+4*n)
  if g.rd(g.symbols['ready_count'])>n:break
  if j==15 and s.mem.r(LAST)==before:print('No sync',s.M,hex(s.mem.r(SM.TDM_RX+0x820)),hex(s.mem.r(SM.TDM_TX+0x838)),hex(s.mem.r(LAST)),g.rd(g.symbols['seq']));raise AssertionError()
 assert s.mem.r(COUNT)==n+1 and s.mem.r(DIR+4*n)==len(pcm) and s.mem.r(OFF)==0 and g.rd(g.symbols['ready_count'])==n+1
 a=RAM+n*0x100000
 out=as_float([s.mem.r(a+4*k) for k in range(len(pcm))])
 assert np.array_equal(out,pcm),(out[:5],pcm[:5],np.max(abs(out-pcm)))
 assert not g.disk
 print(name,'CF -> TDM -> SHARC -> ACK PASS',len(pcm),'frames',s.mem.r(LAST)-before,'chunks',j+1,'blocks','meter+rx ins',min(dur),max(dur))
 return out
ini=[64,64,64,127,64,65,0,0]
def frame(b,params=ini,n=1,note=60,trig=None):
 f=FR.init_frame(sound,4);f.put(0,3);f.put(216,14400);f.put(2648,4400)
 for t in range(n):
  f.header(FR.MACHINE,t,15);f.header(FR.FILTER,t,0)
  f.header(FR.LEVEL,t,100<<8);f.header(FR.NOTE,t,note<<8);f.header(52,t,100<<8)
  f.sound(t,custom[14]);f.param(t,90,110<<8)
  for k,v in zip(dr.slots[:8],params if type(params[0])!=list else params[t]):f.param(t,k,int(v*256))
  if (b==1 if trig is None else trig):f.trigger(t,masks=(34,38,40))
 return f
def monitor(m):
 out=[];vis=[];s=m.s
 def tap(s,ins):
  if s.pc==TPC:vis.append((s.icount,s.mem.r(C['t']),s.mem.r(C['trig']),as_float([s.mem.r(C['lev'])])[0].item()))
  elif s.pc==ret:
   b=s.mem.r(C['buf']);vs=s.mem.r(C['sbase'])
   out.append((s.icount-vis[-1][0],as_float(block(m,b)),[s.mem.r(vs+k*4) for k in range(14,25)]))
 s.on_insn=tap;s.on_insn_pcs={TPC,ret};return vis,out
if __name__=='__main__':
 m=new();s=m.s;g=init()
 print('M',s.M)
 m.block(frame(0).to_bytes());print('post block M',s.M)
 a=transfer(g,s,orig(),'bass',True)
 b=transfer(g,s,fixture(64+256*2),'wave')
 vis,out=monitor(m)
 for j in range(1,5):
  print(j,m.block(frame(j).to_bytes()),vis[-1:],out[-1][0] if out else 0)
  if out:print(out[-1][1][:5],a[(j-1)*32:(j-1)*32+5],out[-1][2])
 assert np.array_equal(a[:128],np.concatenate([o[1] for o in out]))
 print('SHARC output PASS')
