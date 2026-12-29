from pathlib import Path
import pixel57,hashlib
exec(Path('scripts/drum56_pixels.py').read_text().split('pairs=')[0])
assert pixel57.build()==Path('scripts/pixel57.inc').read_text()
print(hashlib.sha256(Path('../builds/OP4-HW74-candidate.syx').read_bytes()).hexdigest(),flush=True)
frames=[];count=0
for row,(t,j) in zip(pixel57.design(),[(14,7),(5,7),(11,7),(12,7),(6,5),(7,10),(8,22),(9,6),(10,5),(13,14)]):
 page=row['page']-1
 i=ord(row['knob'])-65
 if t in dr.types:
  set_drum(t)
  raw={13:dr.epraw,14:dr.kickraw}.get(t,dr.raw)
 else:init(t)
 cx=33+26*(i%4);cy=16+27*(i<4)
 base={(a%128,53-a//128) for a in row['base']}
 for v,points in enumerate(row['new']):
  words[oid[j]]=raw(j,v)
  p=render()
  want={(cx-10+a%21,cy+8-a//21) for a in points}
  crop={(a,b) for a,b in p if abs(a-cx)<=10 and abs(b-cy)<=8}
  assert crop==want,(t,v,sorted(crop^want)[:15])
  if not v and t in (5,11,12):
   delta=base^(p-crop)
   assert delta and all(48<=a<=70 and (34<=b<=50 or (t in (5,11) and 0<=b<=25)) for a,b in delta)
   base=p-crop
  if not v and t==9:
   # HW67 changes only H from OCT to XMOD on this page.
   delta=base^(p-crop)
   assert delta and all(100<=a<=122 and 0<=b<=25 for a,b in delta),sorted(delta)[:12]
   base=p-crop
  if not v and p-crop!=base:
   print('Old widget boundary',t,sorted(base-(p-crop)),sorted((p-crop)-base),flush=True)
   assert all(abs(a-cx)<=11 and abs(b-cy)==9 for a,b in (base^(p-crop))) and not (p-crop)-base
   base=p-crop
  assert p-crop==base,(t,v,sorted((p-crop)^base)[:15])
  if v==90:frames.append(p)
  if v in (0,60,len(row['new'])-1):
   locked=[oid[j]];inv=render();locked=[]
   assert inv^p=={(cx+dx,cy+dy) for dx in range(-11,12) for dy in range(-16,10)},(t,v)
   put(sy['smp_knob_code'],i+1);put(sy['smp_knob_at'],rd(0x4058E8D4))
   labeled=render();put(sy['smp_knob_code'],0)
   assert p!=labeled and all(abs(a-cx)<=11 and cy-16<=b<=cy-10 for a,b in p^labeled),(t,v)
  count+=1
 print(t,row['name'],count,flush=True)
png('pages57',frames,2,4)
print('PixelLab PASS',count,flush=True)
