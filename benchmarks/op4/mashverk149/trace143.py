from profile143 import *
from synth143 import *
x=Run(local127)
for j in range(16):x.go(packet143(20,j,1))
blob=bs.read_span(local127.dsp,STRING,2912)
from op4_native import assemble
g=z.start('check');g.e('R2 = FDEP R0 BY 2:9;');g.raw('.check..end:');g.raw('      .type check.,STT_FUNC;')
pattern=assemble(g.text())[1]
print('pattern',pattern.hex())
base=sw(STRING)+blob.index(pattern)//2
print(hex(base))
def hit(s,ins):
 if (s.pc-base)<40 and s.loopstk and s.loopstk[-1][2] in [32,31]:print(hex(s.pc),[hex(int(a)&0xffffffff) for a in list(s.px.R)[:4]+[s.px.R[8],s.I[1]]])
x.s.on_insn=hit;x.s.on_insn_pcs=set(range(base,base+40))
x.go(packet143(20,16,1))
