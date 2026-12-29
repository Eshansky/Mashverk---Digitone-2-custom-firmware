from chain145 import *
sys.path.insert(0,str(next((p.parents[2]/'local-tools').glob('digitone-2-mod*/skills/*/scripts'))))
import hwrules, dn2frame, encodecheck
from build94 import STOCK
from dnfw.firmware.load import load
st=dn2frame.image_from_sec7(load(STOCK.read_bytes()).container.find(7).unpack())
masks=encodecheck.stock_masks(st)
import os,sys
raw=(p/'final7.bin').read_bytes()
im=dn2frame.image_from_sec7(raw)
for addr in [FX,STD,CODE,SEND,RETURN,EXT,0x200a8640]:
 h,=[h for h in bs.walk(raw).blocks if h.target==addr]
 hi=sw(addr+h.count)
 ins=list(im.linear(sw(addr),end=hi,stop_invalid=False))
 print(hex(addr),hex(sw(addr)),h.count,len(ins))
 for v in encodecheck.check(im,[(sw(addr),hi)],masks)[:7]:print('ENC',hex(v[0]),*v[1:])
 for v in hwrules.check(im,[(sw(addr),hi)]):
  print(v[0],hex(v[1]),hex(v[2]),v[3])
 if addr==FX:
  for a in ins:
   if 0xbc9670<=a.sw<=0xbc9701 or a.sw>=0xbc9816: print(hex(a.sw),a.size,hex(encodecheck.bits(im,a) or 0),a.text)
