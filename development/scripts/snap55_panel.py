"""HW55 panel queue -> live ColdFire setter -> getter. Check stored words too."""
from pathlib import Path
from snap55_ref import anchor
exec(Path('scripts/panel48.py').read_text().split('total=0')[0])
def select(t):
 global ty,slots,oid
 ty=t
 u.mem_write(snd+222,bytes([ty]));call(sy['wr_names'])
 if t==6:
  slots=op.slot_order+op.extra_slots;oid=[p[1] for p in op.params]+op.extra_ids
 else:
  mod={7:wave,8:ch,9:cz,10:west}.get(t,dr)
  slots=mod.slots;oid=mod.ids
event(17,1)
count=0
def check(j,raw,d,want):
 global count
 y=turn(j,raw,d)
 assert y==want,(ty,j,raw,d,y,want)
 count+=1
for t in range(5,15):
 select(t)
 if t not in (6,8,9):
  for j in ([8,15] if t==7 else [0]):
   for q in [0,127*256,67*256,61*256]+[n*256+delta for n in range(4,125,12) for delta in [-3,0,3]]:
    for d in [-127,-1,1,127]:
     check(j,q,d,anchor(q,1 if d>0 else -1,list(range(4*256,125*256,12*256))))
 if t in (8,9):
  for j in ([0,4,9,16,17,18] if t==8 else [4,5]):
   for x in range(128 if t==8 else cz.top[j]+1):
    for d in [-127,127]:
     enc=ch.raw if t==8 else cz.raw
     check(j,enc(j,x),d,enc(j,anchor(x,d//127,list(range(4,125,12) if t==8 else range(0,cz.top[j]+1,12)))))
 levels={5:[15],6:[11,19,27,35],7:[7,10,14],8:[3,7,10,15],9:[10,11],10:[7,15],11:[15],12:[15],13:[15],14:[7,11]}
 for j in levels[t]:
  for x in [0,1,58,99,100,101,127]:
   for d in [-127,-1,1,127]:check(j,x<<8,d,(100 if d>0 else 0)<<8)
 if t==6:
  for j in range(40,48):
   for x in range(10 if j<44 else 128):
    for d in [-127,127]:
     v=max(0,min(9,x+d//127)) if j<44 else anchor(x,d//127,[1,64,127])
     check(j,0x4200|(x if j<44 else x^64),d,v<<8)
     assert call(0x4003713c,ps,op.ids[slots[j]-25])==0x4200
  for j in (4,10,18,26,34):
   for d in (-127,127):check(j,(64-d//127)<<8,d,64<<8)
 for j in {7:[3,4,18,19],10:[2,4,9,23,26,31],13:[8],14:[14]}.get(t,[]):
  for x in [0,1,31,63,64,65,112,127]:
   for d in (-127,127):check(j,x<<8,d,anchor(x,d//127,[1,64,127])<<8)
 print('machine',t,count,flush=True)
select(7)
event(17,0)
check(8,67<<8,1,(67<<8)+3)
print('FUNC panel PASS',count)
event(17,1)
for t,indices,last in [(8,[8,24,25,26,27],7),(9,[0,1],32),(10,[1,10],3),(14,[1],1)]:
 select(t)
 if t==8:u.mem_write(snd+20+2*slots[28],b'\0\0')
 grid=[(127*i+last//2)//last for i in range(last+1)]
 for j in indices:
  for x in range(128):
   for d in (-127,127):
    check(j,x<<8,d,anchor(x,d//127,grid)<<8)
print('Off-grid waves PASS',count,flush=True)
