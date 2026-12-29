"""Drive native OS 1.11 lock APIs in the unpacked candidate. No hardware access."""
from paths129 import *
from bank_time import pattern
import bank_time as bt
from pathlib import Path
exec(Path(__file__).with_name('edges132.py').read_text().split('def run(d):')[0])
PAT=0x4121898c
PT=0x42c5a9a0
M=0x46074000
TMP=0x46040000
def call(g,pc,*args):
 u=g.u;u.mem_write(rig.STACK,be(rig.SENT,*args))
 u.reg_write(K.UC_M68K_REG_SR,0x2000);u.reg_write(K.UC_M68K_REG_A7,rig.STACK)
 try:u.emu_start(pc,rig.SENT,count=9000000)
 except Exception:print('failed',hex(pc),hex(u.reg_read(K.UC_M68K_REG_PC)));raise
 assert u.reg_read(K.UC_M68K_REG_PC)==rig.SENT and u.reg_read(K.UC_M68K_REG_A7)==rig.STACK+4
 return u.reg_read(K.UC_M68K_REG_D0)
def half(g,at,n):
 g.u.mem_write(at,struct.pack('>H',n))
def use(g,pat=PAT):
 g.wr(PT,pat)
 g.wr(M,M+100);g.wr(M+116,M+300);g.wr(M+140,M+320)
 g.u.mem_write(M+300,b'\x4e\x75')
 g.u.mem_write(M+320,b'\x20\x3c'+be(pat+97872)+b'\x4e\x75')
 g.u.ctl_remove_cache(M+300,M+350)
def blank(g,pat=PAT):
 g.u.mem_write(pat,bytes(122204))
 g.u.mem_write(pat+97872,b'\xff'*22256+bytes(2048))
 half(g,pat+122196,128)
 use(g,pat)
def putlock(g,t,j,k,v,flags=0x381):
 half(g,g.rd(PT)+1701*t+2*j,flags)
 assert call(g,0x4003ceee,M,t,j,k,v<<8)&255,(t,j,k,v)
 assert call(g,0x4003cdba,M,t,j,k)&65535==v<<8
def apply(g):
 setup(g,{0:(15,127,1),7:(18,126,127),8:(4,0,1),15:(15,0,126)})
 blank(g)
 for row in [(0,0,35,65),(0,2,41,60,0x7801),(7,3,35,8),(7,127,52,12,0x7811),(15,64,41,62),(0,6,35,0),(8,1,35,4),(0,5,52,101),(7,4,41,99),(7,6,35,110,0)]:
  putlock(g,*row)
base={62,63,190,191}
extra={1,3,72,76}
def check_masks(g):
 def eq(want):
  a,ready,b=pattern(g.ask)
  assert b==base and not ready and a==base|want,(a,ready,b,want)
 eq(extra)
 initial=g.mem(PAT+97872,24304)
 call(g,0x400de718,TMP,PAT+97872)
 blank_at=PAT+97872
 g.u.mem_write(blank_at,b'\xff'*22256+bytes(2048))
 call(g,0x400de51e,blank_at,TMP)
 eq(extra)
 for t,j,k,v in [(0,0,35,65),(0,2,41,60),(7,3,35,8),(7,127,52,12)]:
  assert call(g,0x4003cdba,M,t,j,k)&65535==v<<8
 print('PASS native setter, getter, save and restore, note and trigless, steps 1/128, reverse duplicates')
 half(g,PAT+122196,4);eq({1,3,72})
 g.u.mem_write(PAT+122201,b'\x01');half(g,PAT+1164,1);half(g,PAT+7*1701+1164,128);eq({1,72,76})
 g.u.mem_write(PAT+122201,b'\0');half(g,PAT+122196,128)
 call(g,0x4003d14e,M,0,2);eq({1,72,76})
 ix=PAT+97872+20640+7*101+52;old=g.mem(ix,1)
 for v in [80,255,0]:
  g.u.mem_write(ix,bytes([v]));eq({1,72})
 g.u.mem_write(ix,old);eq({1,72,76})
 for v in [0,1,0x467fffff,0xffffffff]:
  g.wr(PT,v);eq(set())
 print('PASS track lengths, inactive steps, clear, invalid and stale indices, fail closed')
 blank(g,PAT+0x40000);eq(set())
 putlock(g,7,3,52,75);eq({139})
 putlock(g,7,3,52,76);eq({140})
 use(g);eq({1,72,76})
 print('PASS pattern switch without kit change and in-place edit')
def main():
 print(rig.CANDIDATE,hashlib.sha256(rig.CANDIDATE.read_bytes()).hexdigest())
 d=Both();g=Unit(d);apply(g);check_masks(g)
 for k in [0,1,3,62,63]:sample(d,k,em.fixture(113488))
 for k in [0,8,12,126,127]:wt(d,k,wav(2)[1],0)
 g=Unit(d);x=new();apply(g);order=[];milestones={}
 snap=g.mem(PAT,122204);t=g.mem(0x4210c08c,52+1163*16)
 for j in range(10000):
  if j%30==0:
   g.tick()
   slots,ready,kit=pattern(g.ask)
   assert slots==base|extra and kit==base
   for label,need in [('kit',base),('kit+locks',slots)]:
    if ready>=need and label not in milestones:
     milestones[label]=j;print(label,'ready',j/1500)
   if g.status()[0]==6:break
  if g.mem(g.symbols['dirty109'],8)!=bytes(8) or g.rd(g.symbols['wt_job'])==1:
   sync(g,x.s,j&1)
   if not g.rd(g.symbols['active109']):
    for k in [0,1,3,62,63,64,72,76,190,191]:
     if k not in order and x.s.mem.r(e.DIR+k*4 if k<64 else 0x200e8c00+(k-64)*8):
      order.append(k);print(j,k)
 else:raise AssertionError('timeout')
 print('order',order,'all',j/1500)
 assert len(order)==10 and set(order[:4])==base and set(order[4:8])==extra
 assert milestones['kit']<milestones['kit+locks']<j
 assert d.counts()==(0,0) and snap==g.mem(PAT,122204) and t==g.mem(0x4210c08c,len(t))
 bt.monitor(g.ask,bt.time.monotonic())
 assert d.counts()==(0,0)
 print('PASS original kit then p-locks then background. Unchanged kit, pattern and disk.')
if __name__=='__main__':main()
