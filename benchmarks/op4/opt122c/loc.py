from pathlib import Path
import op4_dsp as op,hw50_dsp as hw
from op4_native import dsp as D,assemble
from dnfw.image import bootstream as bs
from dnfw.perc.dsl import Prog
from dnfw.perc import live
import fast81, re,hashlib
here=Path(__file__).resolve().parent
stock=here.parent/'ui121'
data=(stock/'final7.bin').read_bytes()
end=0xbe849d
L=live.layout(sin=fast81.SINE)
L.T["exp2"]=fast81.EXP
def kernel(fn):
 p=Prog(prefix='test122',fast=True)
 hw.kernel(p,'OP4',fn,L,10**.3)
 text=p.text()
 at=text.rindex('      R0 = DM(0x2ddfa8);\n      I4 = R0;')
 part=text[at:]+'\n      R12 = DM(0x2dde9c);'
 section='.SECTION/PM seg_pmco;\n.GLOBAL wr_a.;\nwr_a.:\n'+part+'\n.wr_a..end:\n      .type wr_a.,STT_FUNC;\n'
 return re.sub(r'JUMP 0x0; +// -> wr_test122_sub_sinw\.',r'JUMP 0xbe88d1; // legacy sinw',section)
if __name__=='__main__':
 src=kernel(op.op4);(here/'base.src').write_text(src)
 print('external', [l for l in src.splitlines() if 'sub_' in l][:2])
 _,raw,off=assemble(src,0xbe7600);raw=raw[:off[-1]]
 print(len(raw))
 sw=end-len(raw)//2
 src,raw,off=assemble(src,sw);raw=raw[:off[-1]];(here/'base.asm').write_text(src)
 prev=bs.read_span(data,D.l2_sw_to_load(sw),len(raw))
 print('base',hex(sw),'old',hashlib.sha256(prev).hexdigest(),'new',hashlib.sha256(raw).hexdigest(),'mismatch',sum(a!=b for a,b in zip(raw,prev)))
 print('deltas',[(hex(sw+i//2),x,y)for i,(x,y)in enumerate(zip(raw,prev))if x!=y][:10])
 assert raw==prev
