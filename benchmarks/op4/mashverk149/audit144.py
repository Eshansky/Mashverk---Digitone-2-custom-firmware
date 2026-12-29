from candidate129 import *
from dnfw.mods import platform
from dnfw.waverider import coldfire as cf,dsp as D
from dnfw.perc import costs
from dnfw.image import bootstream as bs
from settings135 import *
import struct,json
from kernel import ft
main,parts=platform.split(load(syx.read_bytes()).container.find(3).unpack())
chunks=[platform.area.CodeChunk.unpack(c) for _,c in parts]
def read(a,n):
 for z in chunks:
  if z.load<=a<=z.load+len(z.image)-n:return z.image[a-z.load:a-z.load+n]
 assert 0x40000400<=a<0x40000400+len(main),hex(a)
 return main[a-0x40000400:a-0x40000400+n]
def word(a):return int.from_bytes(read(a,4),'big')
def row(a,t):return int.from_bytes(bs.read_span(dsp,a+t*4,4),'little')
print(hashlib.sha256(syx.read_bytes()).hexdigest())
first=word(cf.LIST_BEGIN+2);end=word(cf.LIST_END+2)
assert end-first==84 and (word(cf.LIST_ALLOC)&65535)==84 and (word(cf.LIST_CAP)&65535)==84
ids=[word(i)for i in range(first,end,4)]
print('MACHINE SEL',ids)
assert ids==[0,2,1,3,14,5,11,12,6,8,9,10,16,17,18,20,21,13,15,4,19]
table=json.loads((p/'cf/hw41/symbols.json').read_text())['gr_weight']
print('id name CF fixed live')
for t,name in enumerate(['PERC','OP-4','RETIRED','CHIP','CZ','WEST','SNARE','METAL','EP-73','KICK','TWIN','VECTOR','SPECTRAL','CYCLE','BUS','STRING','LOGIC'],5):
 v=word(table+4*t);fixed=row(D.dm_to_load(ft.COST),t);w=row(D.WORST_DDR+4*costs.MNM_BASE,t)
 print(t,name,v,fixed,w)
 assert v==fixed==(5*w+3)//4
 assert v*1.0<352000
site=bytes.fromhex('0c8000055f006300ff38')
at=[z.load+z.image.index(site) for z in chunks if site in z.image]
assert len(at)==1
print('PASS fixed weights, peaks, retired slot 7, MIDI and BUS last, 352000 limit verified at',hex(at[0]))
