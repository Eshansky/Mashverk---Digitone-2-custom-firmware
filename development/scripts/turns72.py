"""Feed a knob delta to the production single / Control All dispatcher.
All calls through the destination selector, track mask and parameter setters are real."""
from isolated72 import *
from dnfw.patch.assemble import assemble
const(0x400563e2,0) # no trig held
const(0x4011f7e4,0)
u.mem_write(0x4011f7e4,assemble(""" move.l %sp@(4),%d0
 cmpi.l #16,%d0
 bne.s 1f
 move.l 0x80063300,%d0
 rts
1: moveq #0,%d0
 rts
"""))
destinations=[]
codehook(0x40037b74,lambda a:destinations.append((a(3),a(1))))
def panel(rid,i,d,group,mask):
 half(kit+23772,mask)
 put(0x80063300,int(group))
 event(i+1,3 if d>0 else -3,True)
 destinations.clear()
 for reg,v in [(UC_M68K_REG_D2,rid),(UC_M68K_REG_D3,i),(UC_M68K_REG_D4,d&0xffffffff),
               (UC_M68K_REG_D5,view+148),(UC_M68K_REG_D7,0),(UC_M68K_REG_A2,view),
               (UC_M68K_REG_A5,0x4011f7e4),(UC_M68K_REG_A6,sp+200),(UC_M68K_REG_A7,sp)]:
  u.reg_write(reg,v)
 end=0x400676ae if group else 0x400677bc
 u.emu_start(0x40067648,end,count=500000)
 assert u.reg_read(UC_M68K_REG_PC)==end,hex(u.reg_read(UC_M68K_REG_PC))
def focus():
 for t in (0,1):
  for j in range(25,65):half(cell(t,j),64<<8)
 def read():return [word(cell(t,k)) for t,k in [(0,43),(1,43),(1,42)]]
 for group,mask in [(False,65535),(True,1),(True,3)]:
  panel(256,7,256,group,mask)
  print('TRK',group,'mask',mask, 'writes',destinations, 'SNARE BODY, WAVE TUN raw, FUND',read())
  assert read()[1]==16384+(256 if fwversion=='71' and mask==3 else 0)
 for t in range(16):
  settype(t,11 if not t%2 else 7)
  half(cell(t,43),16384)
 half(kit+23772,65535)
 for i in range(2048):
  t=(i*7)%16
  select(t);renderpage(t%2)
  rid=actual(0 if t%2 else 7)
  assert rid==256
  before=snapshot()
  panel(rid,0 if t%2 else 7,256 if i%32<16 else -256,False,65535)
  after=snapshot()
  assert destinations==[(t,256)]
  p=cell(t,43)-kit
  assert before[p:p+2]!=after[p:p+2]
  before[p:p+2]=after[p:p+2]
  assert before==after,(i,delta(before,after))
 print('2048 alternating SNARE/WAVE turns PASS')
def sweep():
 typetrack()
 settype(14,4);settype(15,7,7)
 half(kit+23770,1<<14)
 machines=types+[4,7]
 layouts=[]
 for a,n in enumerate(machines):
  select(a)
  layouts.append([syn(n,j) for j in range(call(0x400c24d2,n))] if n!=4 else [])
 for t in range(16):
  for j in range(25,100):half(cell(t,j),8192)
 for bank in ('SYN','FLTR'):
  setup(sv if bank=='SYN' else fv)
  count=0
  for a,n in enumerate(types):
   select(a)
   for j,src in enumerate(layouts[a] if bank=='SYN' else [filt(a%8)]):
    renderpage(j)
    for k,rid in enumerate(src):
     if not rid:continue
     assert actual(k)==rid,(a,n,j,k,actual(k),rid)
     for mask in [65535,0xaaa5]:
      half(kit+23772,mask)
      before=snapshot()
      panel(rid,k,256,True,mask)
      permitted=[]
      after=snapshot()
      for t,m in enumerate(machines):
       if t==14 or (not (mask>>t)&1 and t!=a):continue
       if bank=='SYN':
        if j>=len(layouts[t]):continue
        dst=layouts[t][j][k]
       else:dst=filt(t%8)[k]
       if not dst:continue
       permitted.append((t,dst))
       off=cell(t,slot(dst))-kit
       width=2
       if bank=='SYN' and m==6 and slot(dst) in extra_slots:
        off+=int(j==5);width=1
       before[off:off+width]=after[off:off+width]
      assert before==after,(a,j,k,delta(before,after))
      assert set(destinations)<=set(permitted),(a,j,k,destinations,permitted)
      assert len(destinations)==len(set(destinations))
      count+=1
  print(bank,count,'group turns PASS')
if __name__=='__main__':
 try:
  focus()
  if fwversion!='71':sweep()
 except:diag();raise
