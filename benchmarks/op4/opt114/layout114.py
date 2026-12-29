"""At synth init, after DDR clearing and before the firmware copies the pointer pairs.
Use the same I4 immediate and absolute store encodings as the surrounding stock code.
No arithmetic, no change to status flags, no extra registers or per-block copies.
"""
import struct
from pathlib import Path
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
p=Path(__file__).resolve().parent
site=0x1c14db
primary,mirror=0x254a60,0x257ea8
old=0x804acf90
code=0x200ac000
entry=D.L2_SW+(code-D.L2_LOAD)//2
start=0x200ac400
size=8*32*4
def pointer(t):
 assert 8<=t<16
 return start+128*(t-8)
def inst(op,v):return struct.pack('<HHH',op,v>>16,v&65535)
def jump(dest):return inst(0x63e,dest)
def layout(img):
 at=D.sw_to_load(site)
 initial=bs.read_span(img,at,6)
 assert initial==inst(0xf14,primary)
 assert bs.read_span(img,D.sw_to_load(0x1c1586),6)==inst(0x1114,0x25c434)
 assert 0x200abf80<=code and code+128<=start<start+size<=D.PLATE_SAVE_L2
 for lo,raw in bs.load_regions(img):
  assert lo+len(raw)<=code or lo>=start+size
 seq=b''.join(inst(0xf14,pointer(t))+inst(0x1114,primary+4*t) for t in range(8,16))
 seq+=initial+jump(site+3)
 assert len(seq)==108 and D.l2_sw_to_load(entry)==code
 # Boot stream guarantees zeroed buffers, even when memory is dirty.
 extra=bs.block(code,seq.ljust(128,b'\0'))+bs.block(start,flags=bs.FLAG_FILL,count=size)
 dest=bytearray(bs.insert_before_final(img,extra))
 bs.write_span(dest,at,jump(entry))
 out=D._finish(dest)
 assert bs.walk(out).entry_point==bs.walk(img).entry_point
 assert bs.read_span(out,code,108)==seq and bs.read_span(out,start,size)==bytes(size)
 before=bytearray(out)
 bs.write_span(before,at,initial)
 assert before.count(extra)==1 and before.replace(extra,b'')==img
 print('L2 init',hex(site),'->',hex(entry),'->',hex(site+3),'buffers',hex(start),hex(start+size),'added',len(out)-len(img))
 return out
