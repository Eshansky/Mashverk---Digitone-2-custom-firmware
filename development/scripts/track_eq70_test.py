from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('# Actual FX vector')])
import peq70
u.mem_write(snd+223,b'\7')
constant(0x40030e66,ps+512)
u.emu_start(0x400613ea,0x4006141c,count=200000)
assert u.reg_read(UC_M68K_REG_PC)==0x4006141c
view=rd(rd(stack-28)+12)
vt=rd(view)
print('Filter view',hex(vt),'draw',hex(rd(vt+16)))
assert rd(vt+16)==env['eq69_draw']
assert rd(view+128)-rd(view+124)==8
def page(index):
 call(rd(vt+128),view,index)
 return call(rd(vt+136),view)
def ids():
 return [call(rd(vt+188),view,i) for i in range(8)]
assert page(0)==12
assert ids()==list(range(341,349)),ids()
def draw(values,name):
 for j,v in enumerate(values,341):
  call(0x40037b74,ps,j,v<<8,0,0,1,1)
  assert call(0x4006538e,view,j,ps+3500)==v<<8
 z=pixels(rd(vt+16))
 png(name,[z],1,6)
 return z
z=draw(peq70.defaults,'peq-flat')
assert all((x,26) in z or any(abs(x-24-(v*96+63)//127)<=1 for v in peq70.defaults[4:7]) for x in range(24,121))
z=draw([100,115,91,117,20,71,107,61],'peq')
assert (126,30) in z and (126,23) in z and (126,37) not in z
z=draw([88,31,86,98,33,67,103,79],'peq-mix')
assert page(1)==13 and page(0)==12
u.mem_write(snd+223,b'\6')
assert ids()==[45,46,47,48,39,40,331,49]
print('Native FLTR route and controls PASS')
