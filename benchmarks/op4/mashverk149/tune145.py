"""Pack the ALU and DM operations in the noisy general operator path.
No changes to PRNG order, envelopes, operator state or phase advance.
Regenerate and validate the original assembled image before modifying it."""
from checkop145 import compile145,s,at,check
from bus144 import *
from op4_native import assemble
import re
def pink(data):
 head,loop=s.split('      DM(0x2e527c) = R12;')
 init="""      DM(0x2e527c) = R12;
      R0 = I0;
      DM(0x2e528c) = R0;
      R0 = 0x8;
      DM(0x2e5280) = R0;
      R0 = -0x1f;
      DM(0x2e5284) = R0;
      R0 = 0x9;
      DM(0x2e5288) = R0;
      I0 = 0x2e5260;"""
 assert loop.count('R12 = -0x1f;')==4
 loop=loop.replace('COMP(F6, F15);\n      IF GE F6 = F6 - F15;\n      R12 = 0x8;', 'COMP(F6, F15), R12 = DM(8,I0);\n      IF GE F6 = F6 - F15;')
 assert loop.count('R12 = DM(8,I0)')==4
 for j in range(4):
  k=6*j-23;hist=j*3+8
  a=loop.index(f'      R5 = DM({k}, I3);\n      DM({k+1}, I3) = R5;\n      R4 = DM(4, I3);')
  b=loop.index(f'      F4 = CLIP F4 BY F15;',a)
  part=loop[a:b]
  part=part.replace(f'      R5 = DM({k}, I3);\n      DM({k+1}, I3) = R5;\n','')
  part=part.replace('R4 = R4 XOR R5;',f'R4 = R4 XOR R5, R2 = DM({k}, I3);',1)
  part=part.replace('R4 = R4 XOR R5;',f'R4 = R4 XOR R5, DM({k+1}, I3) = R2;',1)
  part=part.replace('R4 = R4 XOR R5;','R4 = R4 XOR R5, R6 = DM(10,I0);')
  part=part.replace('F4 = PASS F0;\n      R12 = 0x9;\n      COMP(R8, R12);',f'F4 = PASS F0, R5 = DM(0,I0);\n      COMP(R8, R6), R1 = DM({hist}, I3);')
  part=part.replace('      R12 = 0x2e5260;\n      I1 = R12;\n      R5 = DM(0, I1);\n','').replace(f'      R1 = DM({hist}, I3);\n','').replace(', I1)',', I0)')
  assert '0x2e5260' not in part and 'DM(10,I0)' in part
  loop=loop[:a]+part+loop[b:]
 loop=loop.replace('.GLOBAL wr_test122_fi_78.;','      R0 = DM(0x2e528c);\n      I0 = R0;\n.GLOBAL wr_test122_fi_78.;')
 text=head+init+loop
 assert bs.read_span(data,at,len(check))==check
 new=compile145(text)
 (p/'pink145.src').write_text(text)
 bs.write_span(data,at,new)
def meter(data):
 # Telemetry runs after the direct channels have been cleared. Preserve the
 # peak from every consumed input, and continue reading each return normally.
 old=(p/'meter136.src').read_text()
 a=0x200e9900
 raw=loc.assemble(old,sw(a))[1]
 assert bs.read_span(data,a,len(raw))==raw
 print('meter block',[(hex(b.target),b.count) for b in bs.walk(data).blocks if b.target<=a<b.target+b.count])
 off=0x20095000
 # I4 is written on each iteration before reading the occupancy word.
 extra=f"""      R1 = I3;
      R12 = 0x{META+128-0x2df984:x};
      R1 = R12 + R1;
      I4 = R1;
      R1 = DM(0, I4);
      R0 = MAX(R0, R1);
      R1 = 0x0;
      DM(0, I4) = R1;
"""
 sub='      R12 = 0x3e7ffe00;'
 assert sub in old,[q for q in old.splitlines()if 'R12 =' in q]
 text=old.replace(sub,extra+sub)
 (p/'meter145.src').write_text(text)
 new=loc.assemble(text,sw(off))[1]
 bs.write_span(data,a,jump(sw(off)))
 assert len(new)<=512 and all(b.target+b.count<=off or b.target>=off+512 for b in bs.walk(data).blocks)
 return bs.block(off,new+bytes(-len(new)%32))
