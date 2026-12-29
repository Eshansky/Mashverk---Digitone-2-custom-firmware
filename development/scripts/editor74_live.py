# Join the real FX constructor and stock get/set route in one instance.
from pathlib import Path
src=Path('scripts/track_fx70_test.py').read_text()
exec(src[:src.index('seen.clear()')])
for address in (0x40041a40,0x40046bfe,0x400312fe):
 off=address-0x40000400
 u.mem_write(address,bytes(main[off:off+16]))
u.ctl_flush_tb()
routes=Path('scripts/routes72.py').read_text()
m=types.ModuleType('live74')
m.__dict__.update(globals())
m.sy=json.loads(Path('../benchmarks/op4/hw41/symbols.json').read_text())
exec(routes[routes.index('def half(a,v)'):routes.index("if __name__==")],m.__dict__)
u.ctl_flush_tb()
print(hashlib.sha256(Path('../builds/OP4-HW74-candidate.syx').read_bytes()).hexdigest())
put(view+116,m.owner+48,m.model)
def draw():return pixels(handler())
def overview(f):return (52,0) in f and (25,14) in f and (24,46) in f and (35,19) in f
def edit(f):return (101,19) in f and (18,13) in f and (94,0) in f and (35,19) in f
for t in range(16):
 m.settype(t,11 if t%2 else 7)
 m.select(t)
 assert call(rd(vt+196),view,338,0xffffffff)==m.ps(t)
 call(0x40037b74,m.ps(t),340,t*8<<8,0,0,1,1)
 assert get(340)==t*8,(t,get(340))
for t in range(16):
 m.select(t)
 z=draw()
 assert overview(z)
 assert sum((104+j,45) in z for j in range(15))==(t*8*15+63)//127
 press(yes)
 assert edit(draw())
 press(right)
 press(down)
 assert edit(draw())
 m.select((t+1)%16)
 assert overview(draw())
 m.select(t)
 assert overview(draw())
print('16 track switches through FX view, parameter getter and redraw PASS')
