from ana_test import *
import f101_dsp as F
def run(mode,cut=64,res=0,depth=64,track=0,delay=0,ft=6,n=6,note=60,kt=0,off=3,corrupt=False):
 r=sharc_run.Runner(mem,F.SW,regs={'I6':0x2d5000,'I7':0x2d5000},explicit_memory_model=True,approx_recips=True)
 st=r.state
 h.mem.w.clear()
 h._half(180+2*track,ft)
 h._half(2+2*track,note<<8)
 for k,x in enumerate([mode,cut,res,depth,delay,0,0,32,0,1,0,0,0,kt],66):
  h._half(M.frame_offset(k)+146*track,x<<8)
 for a,v in h.mem.w.items():poke(st,a,v)
 ptr=0x270000
 poke(st,P.BUFFERS+4*track,ptr)
 a=F.STATE+128*track
 def val(addr):return struct.unpack('<f',struct.pack('<I',word(st,addr) or 0))[0]
 result=[]
 for i in range(n):
  st.pc_sw=F.SW
  for j in range(32):poke(st,ptr+4*j,live.bits(.25+(.125 if j%2 else -.125)))
  if corrupt:poke(st,ptr+12,0x7fc00000);poke(st,ptr+24,0xff800000)
  poke(st,P.TRIG_WORD,65536<<track if not i else 0)
  poke(st,P.TRIG_WORD+4,1<<track if i==off else 0)
  status,pc,count=fx.run(r,15000,fx.Fixups(),[dsp.SMP_SW])
  assert status=='stop',(status,pc,count)
  x=[val(ptr+4*j) for j in range(32)]
  assert all(math.isfinite(z) and abs(z)<=1 for z in x)
  result.append([round(val(a+16),5),word(st,a+20),round(val(a+32),4),sum(x)/32,sum(x[1::2])/16-sum(x[::2])/16,count])
 print(mode,track,result[-1],flush=True)
 return result
if __name__=='__main__':
 lp=run(0,depth=100);print(lp)
 hp=run(1,track=15)
 assert abs(lp[-1][3]-.25)<.01 and abs(lp[-1][4])<.01
 assert abs(hp[-1][3])<.01 and abs(hp[-1][4]-.25)<.01
 assert [z[1] for z in lp]==[2,2,3,4,4,0]
 assert lp[0][2]>64 and lp[-1][2]==64
 assert run(0,depth=0,delay=50)[0][0]==0
 assert run(0,depth=0)[0][2]<64
 assert run(0,note=72,kt=100)[0][2]>64
 for x in [run(2),run(0,ft=4)]:
  assert all(z[3:5]==[.25,.25] for z in x)
 for mode in [0,1]:
  for cut in [0,127]:run(mode,cut,127,track=7,n=8)

 hold=run(0,off=8,n=12)
 assert abs(hold[6][0]-32/127)<.001 and hold[6][1]==3 and hold[-1][0]==0
 assert run(1,corrupt=True)[2][0]==1
 print('101 LP HP OFF ADSR delay keytrack depth and input protection OK')
 closed=run(0,ft=7,cut=0)
 opened=run(0,ft=7,cut=127,n=10)
 pluck=run(0,ft=7,cut=0,depth=127,n=32,track=15)
 assert all(row[3]==0 for row in closed)
 assert abs(opened[-1][3]-.25)<.01
 assert pluck[2][2]>60 and pluck[4][3]>.10 and 0<pluck[-1][3]<pluck[5][3]<pluck[4][3]
 run(0,ft=7,cut=127,res=127,corrupt=True)
 print('LPG closed, open, transient, decay, invalid input OK')
