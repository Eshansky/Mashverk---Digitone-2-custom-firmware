from filters import *
def make(base):
 inst,parts=dispatcher(base)
 staged,fc=install(inst)
 parts.update(fc)
 dest=bytearray()
 span=[]
 for a,b in sorted(parts.items()):
  print('DSP',hex(a),len(b))
  b=dp.pad(b)
  assert a%32==0 and ((0x2009c400<=a<a+len(b)<=0x200a0000) or (0x200e7400<=a<a+len(b)<=0x200e9000))
  assert all(a+len(b)<=q or a>=q+len(t) for q,t in bs.load_regions(base))
  assert all(a>=prev for prev in span);span.append(a+len(b))
  dest.extend(bs.block(a,b))
 out=D._finish(bytearray(bs.insert_before_final(staged,bytes(dest))))
 assert bs.walk(out).entry_point==bs.walk(base).entry_point and len(out)<=1048575
 for a,b in parts.items():assert bs.read_span(out,a,len(b))==b
 print('Size',len(out),'free',1048575-len(out))
 (work/'test/final7.bin').write_bytes(out)
if __name__=='__main__':make(img)
