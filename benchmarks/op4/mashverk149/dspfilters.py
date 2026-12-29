import sys
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(1,str(p.parent/'opt124d'))
import filter131 as ft,loc115
from dnfw.waverider import dsp as D
from loc115 import bs
def rebuild(img):
 loc115.p=p
 bank,=[a+b.index(ft.l.bank) for a,b in bs.load_regions(img) if ft.l.bank in b]
 a=ft.FILTER
 v=ft.code(bank);v+=bytes(-len(v)%32)
 assert a==0x2009ec00 and a+len(v)<=0x200a0000
 print('filter',hex(a),len(v))
 # replace exactly this block; no changes to LPG, EQ or the delay table
 blocks=bs.walk(img).blocks
 buf=bytearray();seen=0
 for b in blocks:
  if b.target==a:
   print('old',b.count);assert not b.flags&bs.FLAG_FILL
   buf+=bs.block(a,v);seen+=1
  else:buf+=img[b.offset:b.end]
 assert seen==1
 return D._finish(buf)
if __name__=='__main__':
 img=(p.parent/'wt130r/final7.bin').read_bytes()
 (p/'final7.bin').write_bytes(rebuild(img))
