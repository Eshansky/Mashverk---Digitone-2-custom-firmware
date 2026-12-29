from pathlib import Path
import json
root=Path(__file__).resolve().parent
def turns():
 s=(root/'sweepfx119.py').read_text()
 exec(s[s.index('focus=-1'):s.index('def setfx(')],globals())
def verify(raw,j,now):
 assert raw!=now,(j,len(raw))
 cx=33+26*(j%4);y0=27 if j<4 else 0
 assert all(abs(x-cx)<=12 and y0<=y<=y0+5 for x,y in raw^now),(j,(raw^now))
frames={}
if 'fx' in __import__('sys').argv:
 exec((root/'panels123.py').read_text().split('for k in (6,7):')[0])
 print('Package',hashlib.sha256(file.read_bytes()).hexdigest())
 turns()
 for k in (6,7):
  press(yes)
  for i in range(9):press(up)
  for i in range(k):press(down)
  frames['menu'+str(k)]=sorted(pixels(handler()))
  press(yes)
  assert ids()==list(range(377+8*(k-6),385+8*(k-6)))
  frames['fx'+str(k)]=sorted(pixels(handler()))
  for j,x in enumerate(ids()):
   for n in (0,1,45,63,64,120,127):
    setval(x,min(n,fx[k-3][1][j][2]))
    ref=row(snd);focus=-1;idle=pixels(handler());focus=j;now=pixels(handler());focus=-1
    if not(k==7 and not j and ref[12]&127):verify(idle,j,now)
    assert ref==row(snd)
   setval(x,fx[k-3][1][j][3])
  for j in range(8):
   for d in [0,1]:
    if k==7:setval(389,d)
    setval(377+(k-6)*8+j,fx[k-3][1][j][2]*d)
    assert pixels(handler())
  print('FX',k,'focus, boundaries and isolation PASS')
 (root/'fx_pixels.json').write_text(json.dumps(frames))
else:
 exec((root/'filters_ui.py').read_text().split('for k in range(3):')[0])
 print('Package',hashlib.sha256(file.read_bytes()).hexdigest())
 assert [rd(rd(0x4004db38)+4*j) for j in range(11)]==[0,1,4,3,5,2,6,7,8,9,10]
 turns()
 for k in range(3):
  u.mem_write(snd+223,bytes([8+k]))
  vals=[12,67,80,43]+[t[3]for t in filters[k]]+[74]
  def setc(j,v):
   call(0x40037b74,ps,j,v<<8,0,0,1,1)
   assert (call(0x4006538e,view,j,ps+3500)&65535)==v<<8,(j,v)
  for j,v in zip(ids(),vals):setc(j,v)
  frames['flt'+str(k)]=sorted(pixels(rd(vt+16)))
  for j,x in enumerate(ids()):
   for n in (0,1,45,63,64,120,127):
    setc(x,n);focus=-1;idle=pixels(rd(vt+16));focus=j;now=pixels(rd(vt+16));focus=-1
    verify(idle,j,now)
   setc(x,vals[j])
  print('FLTR',k+8,'focus, boundaries and isolation PASS')
 (root/'flt_pixels.json').write_text(json.dumps(frames))
