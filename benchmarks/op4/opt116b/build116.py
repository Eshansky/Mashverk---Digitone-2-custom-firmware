"""Only substitute the three SHARC blocks in a verified, released HW115."""
from pathlib import Path
import loc115,struct,hashlib
from dnfw.firmware.load import load
from dnfw.waverider import dsp as D
from dnfw.image import bootstream as bs
from dnfw.osport.port import assemble
from dnfw import safety
from build94 import STOCK
p=Path(__file__).resolve().parent;v=p.parent/'v115'
base=p.parents[2]/'builds/HW115/DN2-HW115-OS1.11.syx'
sha=lambda x:hashlib.sha256(x).hexdigest()
assert __debug__ and sha(base.read_bytes())=='7bbb4aa671fdcd0a492b55defb9896322534489159a965e08fecda2fce9d38d3'
orig=load(base.read_bytes()).container
data=orig.find(7).unpack()
assert data==(v/'final7.bin').read_bytes()
def optimized():
 s=(v/'synth115.py').read_text().split('def synth(base)')[0]
 s=s.replace('SCR=0x200e9000','SCR=0x2e5260').replace(";c(12,516);i(11,10,'+',12)","")
 s=s[:s.index('  # One voice')]+(p/'voice.frag').read_text()+s[s.index(" g.jump_abs('',0xbe12bf"):]
 (p/'voice116.py').write_text(s)
 s=(v/'disp115.py').read_text().replace('from synth115','from voice116')
 s=s[:s.index(' # Shared MIX')]+(p/'fx.frag').read_text()+s[s.index(' for k in used:g.ld(0'):]
 (p/'disp116.py').write_text(s.split('def extended(img)')[0])
 loc115.p=p
 import disp116 as m
 # Each interpolation interval has the same base value and float32 slope.
 lut=struct.unpack('<257f',bs.read_span(data,D.dm_to_load(m.ft.SINE),257*4))[::2]
 bank=struct.unpack('<129f',bs.read_span(data,m.wv.BANK,516))
 def linear(a):
  return [struct.pack('<ff',x,y-x) for x,y in zip(a,a[1:])]
 assert linear(bank)==linear(lut)
 for n in range(5):assert bs.read_span(data,m.wv.BANK+2064*n,516)==bs.read_span(data,m.wv.BANK,516)
 assert 0x2e5260+17*4<=0x2e52d0
 chunks={m.VEC:m.pad(m.engine(True)),m.SPEC:m.pad(m.engine(False)),m.FX:m.pad(m.disp(0xbed4be))}
 ends={m.VEC:m.SPEC,m.SPEC:0x200e9000,m.FX:m.TAB}
 oldblocks={b.target:b for b in bs.walk(data).blocks if b.target in chunks}
 assert len(oldblocks)==3
 for a,z in chunks.items():
  old=oldblocks[a]
  assert not old.flags and not old.argument and not (len(z)|a)&31
  assert a+len(z)<=ends[a]
  assert all(b.target==a or b.target+b.count<=a or b.target>=a+len(z) for b in bs.walk(data).blocks)
  assert sum(b.target==a for b in bs.walk(data).blocks)==1
  print(hex(a),old.count,'->',len(z))
 assert (p/'disperse.src').read_text().splitlines()[-3:]==(v/'disperse.src').read_text().splitlines()[-3:]
 out=bytearray()
 for b in bs.walk(data).blocks:
  out+=bs.block(b.target,chunks[b.target]) if b.target in chunks else data[b.offset:b.end]
 img=D._finish(out)
 assert bs.walk(img).entry_point==bs.walk(data).entry_point
 def others(d):
  return [d[b.offset:b.end] for b in bs.walk(d).blocks if b.target not in chunks]
 assert others(img)==others(data)
 for a,b in chunks.items():assert bs.read_span(img,a,len(b))==b
 print('Only the three audio kernels changed. All other DSP blocks byte-identical.')
 return img
def pack(d):
 assert len(d)<1048576
 syx=assemble(STOCK.read_bytes(),orig.find(3).unpack(),d)
 fw=load(syx).container
 assert fw.find(7).unpack()==d
 for k in (2,3,4,5,8):assert orig.find(k)==fw.find(k)
 ok,desc=safety.report(safety.preflight(load(STOCK.read_bytes()),syx));print(desc);assert ok
 out=p/'stage';out.mkdir(exist_ok=True)
 f=out/'DN2-HW116-OS1.11.syx';f.write_bytes(syx)
 (out/'SHA256SUMS').write_text(sha(syx)+'  '+f.name+'\n')
 (p/'final7.bin').write_bytes(d)
 print('SHARC',len(d),'remaining',1048575-len(d))
 print(f.name,len(syx),sha(syx))
if __name__=='__main__':pack(optimized())
