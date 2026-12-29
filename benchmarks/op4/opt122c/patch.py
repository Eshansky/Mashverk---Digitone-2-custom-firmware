from loc import *
import renderer
first=0xbe7651
def build():
 from op4_filter import bank
 import struct
 assert [i for i,(a,b,c) in enumerate(struct.iter_unpack('<fff',bank)) if a==1.]==[64]
 assert struct.unpack_from('<fff',bank,64*12)==(1.,0.,0.)
 assert bs.read_span(data,op.base-len(op.sine)-len(bank),len(bank))==bank
 def emit(fn,finish=False):
  text=kernel(fn)
  if finish:text=text.replace('      R12 = DM(0x2dde9c);',f'      JUMP {end:#x};\n      R12 = DM(0x2dde9c);')
  s,b,offs=assemble(text,first)
  (here/(('new' if finish else 'old')+'.asm')).write_text(s)
  return b[:offs[-1]]
 src=emit(op.op4);dst=emit(renderer.render,True)
 at=D.l2_sw_to_load(first)
 print('kernel',hex(at),len(src),len(dst),'slack',len(src)-len(dst))
 assert len(src)==(end-first)*2 and bs.read_span(data,at,len(src))==src
 assert len(dst)<=len(src)
 out=bytearray(data)
 bs.write_span(out,at,dst.ljust(len(src),b'\0'))
 updated=D._finish(out)
 assert bs.read_span(updated,at,len(src))==dst.ljust(len(src),b'\0')
 back=bytearray(updated);bs.write_span(back,at,src)
 assert D._finish(back)==data and len(updated)==len(data)
 return updated
if __name__=='__main__':
 (here/'final7.bin').write_bytes(build())
