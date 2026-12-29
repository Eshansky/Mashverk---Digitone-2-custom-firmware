from lab107 import *
src=Path('scripts/ep49_ui.py').read_text()
src=src[src.index('from op4_coldfire import'):src.index(' assert len(texts)==8')]
src=src[:src.index('sy=json.')]+"""sy=json.loads((y/'cf/hw41/symbols.json').read_text())
import drum_layout as w
ty=15;N=8;oid=w.ids[:8];raw=lambda j,x:x<<8
"""+src[src.index('snd=kit'):]
src=src.replace('patch=w.defaults[w.types.index(ty)].copy()','patch=[64,64,64,127,64,65,0,0]')
src=src[:src.index('  if arg(3)==44')]+"""  texts.append((arg(2),arg(3),string(arg(8))))
"""+src[src.index('for addr in (view+512'):]
src=src.replace('assert call(0x400c24d2,ty)==N//8','print("pages",call(0x400c24d2,ty), "active",call(sy["wr_active"]));assert call(0x400c24d2,ty)==N//8')
exec(src)
print('pixels',len(pixels))
assert all(n in [t[2] for t in texts] for n in 'TUN1 SMP1 FLT1 DEC1 TUN2 SMP2 MIX LOOP'.split())
print('TWIN UI PASS')
