from ana_test import *
import lpg_dsp as F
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
 for ft in range(6):
  assert all(row[3:5]==[.25,.25] for row in run(0,ft=ft))
 closed=run(0,cut=0)
 opened=run(0,cut=127,n=10)
 assert all(row[3]==0 for row in closed)
 assert abs(opened[-1][3]-.25)<.01
 for d in (0,32,64,96,127):
  p=run(d,cut=0,depth=127,n=32,track=15)
  assert p[2][2]>60 and p[3][2]<p[2][2] and p[-1][2]<p[5][2]
  if d:assert p[-1][2]>prev
  prev=p[-1][2]
  k=F.damp(d);g=1;n=0
  while g>.01 and n<3200:g*=1-min(.95,k*(.75+1.6*g));n+=1
  assert abs(n/1.5-F.decay_ms(d))<1
  print('DAMP',d,n/1.5,'ms')
 run(0,cut=127,res=127,corrupt=True)
 print('LPG PASS')
