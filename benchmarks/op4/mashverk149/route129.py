"""Exercise the staged firmware, including its packet parser, ISR, SHARC and return ACK. No MIDI I/O."""
from bench127 import new,e,np,render,init127,p
import struct,hashlib,json,sys,time,zlib,wave
import rig147 as rig
from rig147 import be,packet,decode87
rig.ROOT=p;rig.CANDIDATE=p/'stage/DN2-HW149-OS1.11.syx'
assert rig.load(rig.CANDIDATE.read_bytes()).container.find(7).unpack()==(p/'final7.bin').read_bytes()
ui=json.loads((p/'cf/hw41/symbols.json').read_text())
SM=e.SM;D=e.D
def reader(f):
 with wave.open(str(f),'rb') as w:
  assert (w.getnchannels(),w.getframerate(),w.getsampwidth())==(1,48000,2)
  a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('>i2').tobytes()
 return struct.pack('>6I',0,len(a),48000,0,len(a)//2-1,0x7f000000)+bytes(40)+a
files=sorted((p.parent/'cycle-lab/LAB-ONLY').glob('*.wav'))
def new_pair():
 g=rig.Rig()
 g.u.mem_map(0x4e6df000,0x3000)
 g.u.mem_write(ui['wr_poll'],bytes.fromhex('70004e75'))
 g.wr(0x4461b68c,0)
 x=new()
 return g,x
def sync(g,s,h,sh=8,corrupt=False):
 mem=s.mem;pg=mem.r(SM.TDM_PAGE)&1
 tx=0x4e6e0100+h*2048;rx=0x4e6df100+h*2048
 for j in range(64):
  k=4*(16*(j>>1)+14+j%2)
  g.wr(rx+k,mem.r(SM.TDM_TX+2048*pg+k)>>(8-sh))
 g.u.mem_write(tx,bytes(2048));e.call(g,ui['smp_tdm'],h)
 data=np.frombuffer(g.mem(tx,2048),dtype='>u4')
 pg=h;mem.w(SM.TDM_PAGE,pg)
 for j in range(32):
  for k in range(j*16+8,j*16+16):mem.w(SM.TDM_RX+pg*2048+4*k,(int(data[k])<<sh)&0xffffffff)
 if corrupt:
  q=SM.TDM_RX+pg*2048+4*41;mem.w(q,mem.r(q)^(1<<sh))
 s.pc=D.SMP_SW
 res=s.run(max_insns=40000,until={D.PING_SW})
 assert res=='until',(res,hex(s.pc))
def finish(g,x,bad=False):
 assert g.rd(g.symbols['wt_job'])==1
 before=x.s.mem.r(e.LAST)
 for j in range(1600):
  sync(g,x.s,j&1,8 if j%4<2 else 0,bad and j==0)
  if bad and j<=7:assert x.s.mem.r(e.LAST)==before
  if g.rd(g.symbols['wt_job'])==2:break
 else:raise AssertionError((g.rd(g.symbols['sample_at']),hex(x.s.mem.r(e.LAST)),hex(x.s.mem.r(e.RX+8)),hex(x.s.mem.r(0x200bf048))))
 n=len(g.sent);e.call(g,g.symbols['twin_poll'],0)
 assert len(g.sent)==n+1 and g.rd(g.symbols['wt_job'])==0
 w=g.sent[-1];r=decode87(w[6:-1]);assert packet(r)==w and r[4]==0xc1
 return r,j+1
def upload(g,x,n,src,bad=False,old=False):
 name=('/transfers-261228/'+n).encode()+b'\0'
 slot=int(n[2:5])-1;gain=int(n[6:11])
 u=g.ask(0x40,be(len(src))+name)
 assert u[0]==1,u
 token=int.from_bytes(u[1:5],'big')
 for off in range(0,len(src),32768):
  t=src[off:off+32768];d=be(token,len(t),off)+t if old else rig.block(token,t,off)
  r=g.ask(0x42 if old else 0x46,d);assert r==b'\1'+be(token,len(t),off),r
 end=be(token,len(src))
 assert g.ask(0x41,end)=='ignored'
 r,blocks=finish(g,x,bad)
 assert r[2:]==struct.pack('>HB',g.seq&65535,0xc1)+b'\1'+end,r
 assert g.ask(0x41,end)==b'\1'+end
 check(x,slot,gain,src)
 return blocks
def check(x,slot,gain,src):
 mem=x.s.mem;addr=0x200e8c00+8*slot
 assert mem.r(addr)==(len(src)-64)//4096,(slot,mem.r(addr))
 assert abs(float(e.as_float([mem.r(addr+4)])[0])-gain/10000*32768/32767)<1.e-6
 at=0x8a000000+slot*262144
 data=np.fromiter((mem.r(at+i) for i in range(0,len(src)-64,4)),dtype='<u4')
 pcm=np.frombuffer(src[64:],dtype='>i2')
 assert np.array_equal(data.view('<i2'),pcm),slot
def demo():
 g,x=new_pair();print('files',len(files),'profile',g.ask(1)[-12:])
 for f in [files[0],files[51]]:
  a=reader(f)
  ticks=upload(g,x,f.stem,a,True)
  print('upload',f.name,ticks)
  peak=max(abs(render(x,18,b,params=[64,int(f.stem[2:5])-1,50,64,0,0,0,104])[0][0]).max() for b in range(28))
  print('audio peak',peak);assert peak>0
 assert not g.disk
if __name__=='__main__':demo()
