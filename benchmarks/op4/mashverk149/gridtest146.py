from lab97 import *
exec((y/'ui.py').read_text().split('for id in [*range')[0])
print((y/'stage/SHA256SUMS').read_text())
sym=json.loads((y/'cf/hw41/symbols.json').read_text())
print('api',hex(sym['fxgrid146']))
ctx=0x44604400;M=0x44606400;tab=0x41010000;grid=0x80090000
def held(*steps):
 put(grid+600,0,0,0,0,0x01000000 if steps else 0)
 for j in steps:
  for b in range(32):
   a=grid+600+4*(j//32);save=rd(a)
   put(a,save|1<<b)
   if call(0x4019c40c,grid+600,j)&255:break
   put(a,save)
  else:assert False
def val(k,j=2):return call(sym['sl_lock_get'],tab,0,j,2+k)&65535
u.mem_write(tab,b'\xff'*22256+bytes(2048))
constant(0x4003efde,ctx);constant(0x4004f896,128)
put(ctx+44,M);put(ctx+60,0)
put(M,M+100);put(M+116,M+300);put(M+140,M+320)
u.mem_write(M+300,b'\x4e\x75');constant(M+320,tab)
put(0x446478c8,0);put(view+108,grid)
def select(m):
 held();call(env['select97'],snd,0,m);pixels(handler());assert len(ids())==8
def edit(i,d):
 for r in range(40):
  old=val(i)
  turn(i+1,d)
  if val(i)!=old:break
 return r+1
select(2);held(2);put(ctx+60,1);turn(1,1)
assert val(0)==65535 and call(sym['sl_lock_get'],tab,1,2,2)==65535
put(ctx+60,0)
for m in (0,1,2,3,4,5,6,7,8):
 select(m);idrow=ids()
 base=row(snd)
 held(2,13,127)
 print('machine',m,'ids',idrow,'base',base[8:16],flush=True)
 for k,id0 in enumerate(idrow):
  clicks=edit(k,1)
  locked=val(k)
  assert val(k,13)==val(k,127)==locked and val(k,1)==65535
  assert row(snd)==base
  if not id0: assert locked==65535;continue
  print(' ',k,clicks,hex(locked))
  assert locked>>8==m,(m,k,locked)
  assert locked&255<128
 show('lock-'+str(m))
 if m==0:
  held();press(yes);held(6,8)
  for k in range(8):
   turn(k+1,1);key(41+k,1);key(41+k,0)
   assert val(k,6)==val(k,8)==65535 and row(snd)==base
  held();press(no);held(2,13,127)
 for k in range(8):
  key(41+k,1);key(41+k,0)
  assert val(k)==val(k,13)==val(k,127)==65535
  assert row(snd)==base
 assert bytes(u.mem_read(tab,24304))==b'\xff'*22256+bytes(2048)
print('PASS grid buttons, turns, multistep, edit exclusion, controls, no writes to base sound')
