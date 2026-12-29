"""Replay application startup from the same image with a persistent virtual bank.
Do not call auto_read, mount_tick, or twin_poll from the harness."""
from pathlib import Path
import bankemu as em
d=em.Disk();em.mark(d);temp=em.Emu(d);assert temp.boot()[:2]==(4,2)
x=em.orig()
em.upload(temp,x,b'/bass\0')
del temp
source=Path(__file__).with_name('automatic.py').read_text()
exec(source[:source.index('for step in range(50):')])
sy=json.loads((TEST/'symbols.json').read_text())
card=ev['esdhc'].card
from emu.esdhc import Card
card.blocks=48340992;card.ext_csd=Card(capacity_blocks=48340992).ext_csd
print('ready',read(0x4461b68c),'geometry',read(0x4461b6b0))
if read(0x4461b68c)==1:u.mem_write(0x4461b6b0,em.be(48340992))
old_read=card.data_for;old_write=card.write_data
trace=[];calls=[]
def data(idx,arg=0,length=None):
 if idx==18 and em.FIRST<=arg<em.STOP:
  trace.append((arg,length))
  return d.op(arg,length,None)
 return old_read(idx,arg,length)
def write(idx,arg,payload):
 assert idx!=25 or arg<em.FIRST or arg>=em.STOP
 return old_write(idx,arg,payload)
card.data_for=data;card.write_data=write
def touch(uc,addr,*_):
 calls.append(addr)
 if len(calls)<4:print('UI call',hex(addr),'geometry',read(0x4461b6b0),'state',read(sy['job']))
at(sy['twin_poll'],touch)
for step in range(70):
 start,n,why=spin(m,start,10000000,pits=timers)
 assert why=='limit',why
 if step%5==4:print('window',step+1,hex(start),'calls',len(calls),'sector reads',len(trace),'job',read(sy['job']),'phase',read(sy['phase']),'slot',read(sy['index0']))
 if read(sy['phase'])==2:break
assert calls and read(sy['phase'])==2 and read(sy['job'])==4
assert bytes(u.mem_read(em.BANK,len(x)))==x and read(sy['bank']+64*76)==1
print('Real application UI thread restored bass from the emulated +Drive. No MIDI or direct calls to TWIN. PASS')
