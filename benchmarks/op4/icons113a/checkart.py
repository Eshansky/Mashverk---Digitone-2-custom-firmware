"""Compare the FX page and all FX list states to the approved grids,
and run the SYN left-hand renderer with a fixture list of 16 real type IDs."""
from pathlib import Path
from artwork import decode,choice,manifest
exec(Path(__file__).with_name('ui.py').read_text().split("show('pg');press(yes)")[0])
from hashlib import sha256
print('Source',file.name,sha256(file.read_bytes()).hexdigest())
assert file.read_bytes()==(y/'stage/DN2-HW113a-OS1.11.syx').read_bytes()
def top(pts):return {(x,63-j)for x,j in pts}
def equal(a,b,title):
 d=a^b
 assert not d,(title,len(d),sorted(d)[:16])
frame0=top(pixels(handler()))
equal(frame0,decode(manifest['data'][0][1]),'BYPASS')
print('Idle BYPASS exact to 128x64 mockup PASS')
fx={}
for a in range(5):
 press(yes if a==0 else right)
 for j in range(5):press(up)
 for j in range(a):press(down)
 press(yes)
 selected=row(snd)
 press(right)
 for j in range(5):press(up)
 for j in range(5):
  q=top(pixels(handler()))
  equal(q,decode(manifest['states'][a][j][1]),('menu',a,j))
  assert selected==row(snd)
  if a==j:fx[j]=q
  press(down)
 press(no)
 assert selected==row(snd)
press(right)
for j in range(5):press(up)
press(yes)
equal(frame0,top(pixels(handler())),'BYPASS after NO/YES')
print('5 active inserts x 5 cursor positions, full screens pixel exact, NO/YES and round markers PASS')
# Native 0x4005b898 (SYN pane) up to the right-side list function. No substitute for row type or icon/label draw.
sy=json.loads((y/'cf/hw41/symbols.json').read_text())
tv=0x800a0000; items=tv+1024
types=[0,2,1,3,14,5,11,12,6,7,8,9,10,13,15,4]
names=['SYN']*4+['MIDI','PERC','OP-4','WAVE','CHIP','CZ','WEST','SNARE','METAL','EP-73','KICK','TWIN']
assert rd(0x4005b8ae)==sy['ms_icon_hook'] and rd(0x4005b8ca)==sy['ms_label_hook']
put(tv+388,items,items+8*len(types),items+8*len(types))
for i,t in enumerate(types):
 addr=items+0x200+32*i
 put(items+8*i,addr,0)
 put(addr,0,t)
def label():
 adr=call(sy['ms_label_c'],tv)
 return bytes(u.mem_read(adr,12)).split(b'\0')[0].decode()
def block():
 data=bytes(u.mem_read(c+32,1024))
 return {(x,j)for x in range(128) for j in range(64) if data[8*x+7-j//8]&(1<<(j%8))}
syn={}
from unicorn import UC_HOOK_MEM_INVALID
def invalid(uc,how,adr,sz,val,data):
 print('unmapped',hex(uc.reg_read(UC_M68K_REG_PC)),hex(adr),'sp',hex(uc.reg_read(UC_M68K_REG_A7)),hex(uc.reg_read(UC_M68K_REG_A0)))
 return False
u.hook_add(UC_HOOK_MEM_INVALID,invalid)
for i,t in enumerate(types):
 put(tv+420,i,0)
 assert call(0x4005b162,tv)==t
 assert label()==names[t],(t,label())
 u.mem_write(c+32,bytes(1024))
 put(sp,0x80001000,tv,c)
 u.reg_write(UC_M68K_REG_A7,sp-24)
 u.reg_write(UC_M68K_REG_A2,tv)
 u.reg_write(UC_M68K_REG_A3,0x4011545c)
 u.reg_write(UC_M68K_REG_D2,c)
 u.emu_start(0x4005b898,0x4005b8ec,count=1500000)
 assert u.reg_read(UC_M68K_REG_PC)==0x4005b8ec
 q=block()
 if t in [8,9,10,4]:
  key={8:3,9:4,10:5,4:6}[t]
  img={(x,z)for x,z in q if 8<=x<=41 and 16<=z<=37}
  ref=decode(manifest['data'][key][choice[key]])
  equal(img,{(x,z)for x,z in ref if 8<=x<=41 and 16<=z<=37},names[t])
  assert any(43<=z<=53 and 9<=x<39 for x,z in q)
  syn[t]=q
  print('Native',names[t],len(img),'pixels, exact icon, label visible PASS')
 put(tv+424,1)
 assert label()=='SYN' and call(sy['ms_icon_c'],c,tv)==0
 assert block()==q
print('16 types including MIDI, FLTR stays on native path PASS')
(y/'panels.json').write_text(json.dumps([sorted(q)for q in [frame0,fx[0],fx[4],*(syn[k] for k in [8,9,10,4])]]))
