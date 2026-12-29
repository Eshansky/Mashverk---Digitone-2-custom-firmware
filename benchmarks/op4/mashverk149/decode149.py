from chain145 import *
sys.path.insert(0,str(next((p.parents[2]/'local-tools').glob('digitone-2-mod*/skills/*/scripts'))))
import hwrules, dn2frame, encodecheck, sim
from build94 import STOCK
from dnfw.firmware.load import load
from candidate129 import syx
from dnfw.mods import platform
old=load((p.parent/'mashverk148/stage/DN2-HW148-OS1.11.syx').read_bytes()).container
new=load(syx.read_bytes()).container
print(hashlib.sha256(syx.read_bytes()).hexdigest())
for i in [2,4,5,8]:assert new.find(i)==old.find(i)
a,b=platform.split(old.find(3).unpack());c,d=platform.split(new.find(3).unpack())
assert a==c and [x for x in b if x[0]!=b'ANIZ']==[x for x in d if x[0]!=b'ANIZ']
print('ColdFire unchanged except ANIZ. Boot, updater, storage, weights identical')
st=dn2frame.image_from_sec7(load(STOCK.read_bytes()).container.find(7).unpack())
masks=encodecheck.stock_masks(st)
def exercise(f,issue):
 raw=f.find(7).unpack()
 im=dn2frame.image_from_sec7(raw); h,=[h for h in bs.walk(raw).blocks if h.target==FX]
 start=0xbc968d; end=0xbc96e0
 ls=list(im.linear(sw(FX),end=sw(FX+h.count),stop_invalid=False))
 for a in ls:
  if 0xbc969b<=a.sw<0xbc96a2: print(hex(a.sw),hex(encodecheck.bits(im,a)),a.text)
 errors=hwrules.check(im,[(sw(FX),sw(FX+h.count))])
 print('BUS auxiliary rule warnings',errors)
 if not issue:
  assert not errors
  assert not encodecheck.check(im,[(start,end)],masks)
  assert all('EXP R8' not in ins.text for ins in ls)
  assert not h.count%32
  assert not any(b.kind=='invalid'for b in ls)
 s=sim.Sim(im);s.I[0]=CACHE
 results=[]
 for v in range(128):
  s.mem.w(CACHE+23*4,v)
  for channel in range(2):
   s.mem.w(META+48,channel)
   s.pc=start;s.px.R[6]=48;s.px.R[7]=92
   for k in range(50):
    if s.pc==end:break
    s.step()
   assert s.pc==end
   spread=((v or 64)-64)//2*(1 if not channel else -1)
   pair=tuple(s.px.R[x]for x in (6,7))
   expected=tuple(s.mem.r(LUT+16*(n+spread)+4)for n in (48,92))
   results.append(pair==expected)
   if v in (1,64,127):
    print(v,'LR'[channel],'signed offset',(s.I[1]-LUT)//16-92,'expected',spread)
 print('offsets match',sum(results),'of',len(results))
 assert all(results)!=issue
exercise(old,True)
exercise(new,False)
print('BUS opcode and offsets PASS')
