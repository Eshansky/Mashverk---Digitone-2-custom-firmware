"""Recreate and verify each HW123 DSP region, then replace just four render kernels."""
from pathlib import Path
from dnfw.firmware.load import load
from dnfw.image import bootstream as bs
from dnfw.waverider import dsp as D
from op4_native import assemble
import hashlib,loc,renderer,op124,loc115,filters,filter124,effects,inserts124
import lpg_dsp as l
p=Path(__file__).resolve().parent
loc115.p=p
file=p.parents[2]/'builds/HW123/DN2-HW123-OS1.11.syx'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert __debug__ and sha(file.read_bytes())=='58e5bbb1d7491faaa73b6c6ef51e0309a9c7d49b6ecbfb13dbf8cf41684551b7'
prev=load(file.read_bytes()).container
img=prev.find(7).unpack()
assert img==(p.parent/'machines123/final7.bin').read_bytes()
start=0xbe7651
stop=loc.end
def op(mod):
 txt=loc.kernel(mod.render).replace('      R12 = DM(0x2dde9c);',f'      JUMP {stop:#x};\n      R12 = DM(0x2dde9c);')
 if mod is op124:txt=mod.center(txt)
 src,b,ofs=assemble(txt,start);(p/(mod.__name__+'.asm')).write_text(src)
 size=2*(stop-start)
 print('OP4',mod.__name__,ofs[-1],size)
 assert ofs[-1]<=size
 return b[:ofs[-1]].ljust(size,b'\0')
def pad(a):return a.ljust((len(a)+31)&~31,b'\0')
def build():
 at=D.l2_sw_to_load(start)
 before=op(renderer);after=op(op124)
 assert bs.read_span(img,at,len(before))==before
 mod=bytearray(img);bs.write_span(mod,at,after)
 bank,=[a+b.index(l.bank) for a,b in bs.load_regions(img) if l.bank in b]
 def make(ff,ii):
  return {ff.FILTER:pad(ff.code(bank)),ff.FOLD:pad(ii.effect(False,0xbed4d3)),ff.DUB:pad(ii.effect(True,0xbed4d3))}
 old=make(filters,effects)
 new=make(filter124,inserts124)
 for addr,v in old.items():
  assert bs.read_span(img,addr,len(v))==v
  m,=[b for b in bs.walk(img).blocks if b.target==addr]
  assert len(v)==m.count and not m.flags and not m.argument
  print(hex(addr),len(v),'->',len(new[addr]))
  assert all(t.target==addr or t.target+t.count<=addr or t.target>=addr+len(new[addr]) for t in bs.walk(img).blocks)
  assert addr+len(new[addr])<={ff:limit for ff,limit in [(filters.FOLD,filters.DUB),(filters.DUB,filters.TABLE),(filters.FILTER,0x200a0000)]}[addr]
 def swap(raw,parts):
  out=bytearray()
  for b in bs.walk(raw).blocks:
   out+=bs.block(b.target,parts[b.target]) if b.target in parts else raw[b.offset:b.end]
  return D._finish(out)
 out=swap(mod,new)
 assert bs.walk(out).entry_point==bs.walk(img).entry_point
 for addr,v in new.items():assert bs.read_span(out,addr,len(v))==v
 back=bytearray(out);bs.write_span(back,at,before)
 assert swap(back,old)==img
 print('Four kernels reversible, all other DSP bytes unchanged',len(out),'headroom',1048575-len(out),sha(out))
 (p/'final7.bin').write_bytes(out)
 return out
if __name__=='__main__':build()
