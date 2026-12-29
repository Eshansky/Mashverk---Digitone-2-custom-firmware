from bench115 import *
from candidate115 import dsp
from dnfw.waverider import dsp as D
from dnfw.image import bootstream as bs
starts=[0x200e4000,0x200e6000,0x200a8000]
def sw(a):return D.L2_SW+(a-D.L2_LOAD)//2
def profile(frame,code):
 for addr in starts:
  blk=next(b for b in bs.walk(code).blocks if b.target==addr)
  print(hex(addr),blk.count,flush=True)
 for k,fx in [(16,None),(17,None),(16,default)]:
  x=frame()
  for b in range(12):meter(x,packet(k,b,1,fx=fx))
  rec=[]
  def mark(s,_):
   rec.append((hex(s.pc),s.icount,int(cm.lib.hits114(4)),int(cm.lib.hits114(5))))
  x.s.on_insn=mark;x.s.on_insn_pcs={sw(starts[0]),sw(starts[2])}|{0xbe12bf,0xbed4be}
  meter(x,packet(k,12,1,fx=fx))
  for j in range(0,len(rec)-1,2):
   d=np.subtract(rec[j+1][1:],rec[j][1:]);print(k,rec[j][0],rec[j+1][0],'INS/DDR/L2',d,'estimate',round(cycles(d),1),flush=True)
if __name__=='__main__':profile(new,dsp)
