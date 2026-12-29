"""Pack the per-sample scalar work with independent loads. No reassociation."""
import sys
from bus144 import *
LUT=0x2e5260
constants=[4.,1.,32.,.25,72.25,0.,.5,-4.,.0032,.46]
def fold(data):
 sys.path.insert(1,str(p.parent/'opt124d'))
 import inserts124 as ins
 loc.p=p
 old=ins.effect(False,FEND)
 assert bs.read_span(base,ins.FOLD,len(old))==old
 text=(p/'fold123.src').read_text()
 head,loop=text.split('      LCNTR = 32, DO foldend UNTIL LCE;')
 _,tail=loop.split('foldend:\n')
 # R12 is the exponent mask on entry, reloaded at the same point in every loop.
 init='\n      '.join([f'R0 = 0x{int.from_bytes(struct.pack("<f",v),"little"):08x};\n      DM(I3,M6) = R0;' for v in constants]+[f'R0 = DM({n},I2);\n      DM(I3,M6) = R0;' for n in (37,36,31,32)])
 loop=f'''
      I3 = {LUT:#x};
      {init}
      I3 = {LUT:#x};
      R12 = 0x7f800000;
      LCNTR = 32, DO foldend UNTIL LCE;
      R5 = DM(I4,M6);
      R0 = R5 AND R12, R1 = DM(0,I3);
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      F5 = CLIP F5 BY F1;
      F2 = F5 - F10;
      F2 = F2 * F9;
      F10 = F10 + F2;
      R9 = PASS R9;
      IF EQ R10 = R10 - R10;
      F2 = F5 - F10;
      F3 = ABS F2, R12 = DM(5,I3);
      F3 = F3 - F11, R1 = DM(10,I3);
      COMP(F3,F12);
      IF LE JUMP 0x0;                   // -> wr_fold123_else_3.
      R1 = 0x3c75c28f;
.GLOBAL wr_fold123_else_3.;
wr_fold123_else_3.:
      F3 = F3 * F1, R1 = DM(11,I3);
      F11 = F11 + F3, R12 = DM(1,I3);
      F3 = F11 * F1, R1 = DM(12,I3);
      F3 = F3 + F1;
      F3 = MAX(F3,F12), R12 = DM(2,I3);
      F3 = MIN(F3,F12), R12 = DM(3,I3);
      F2 = F2 * F3, R3 = DM(13,I3);
      F2 = F2 + F3;
      F2 = F2 * F12, R12 = DM(4,I3);
      F2 = F2 + F12, R12 = DM(5,I3);
      R0 = TRUNC F2;
      F1 = FLOAT R0 BY R12, R12 = DM(6,I3);
      F2 = F2 - F1;
      F2 = F2 - F12, R12 = DM(7,I3);
      F1 = ABS F2;
      F1 = F1 * F12, R12 = DM(1,I3);
      F1 = F1 + F12;
      F2 = F1 * F1;
      F2 = F2 - F12;
      F2 = F2 * F4;
      F2 = F2 * F1;
      F1 = F1 - F2, R2 = DM(8,I3);
      F1 = F1 - F6;
      F1 = F1 - F13;
      F2 = F2 * F1;
      F13 = F13 + F2, R2 = DM(9,I3);
      F1 = F1 - F14;
      F1 = F1 * F15;
      F14 = F14 + F1, R12 = DM(0,I3);
      F1 = F14 * F2;
      F8 = F8 + F7;
      F1 = F1 - F5;
      F1 = F1 * F8;
      F1 = F1 + F5;
      F1 = CLIP F1 BY F12;
      R12 = 0x7f800000;
foldend:
'''
 s=head+loop+tail
 (p/'fold144.src').write_text(s)
 _,raw,_=loc.assemble(s,sw(ins.FOLD));assert len(raw)<=768
 bs.write_span(data,ins.FOLD,raw.ljust(768,b'\x00'))
 print('FOLD',len(old),len(raw))
 return b''

def ladder(text):
 # Keep the original ladder, state updates, saturation order and float bits.
 # R7 no longer carries DRV once F14 is ready. R12 can hold the exponent mask.
 # Use the same transient 32-sample buffer as the *later* voice insert.
 start=text.index('      LCNTR = 32, DO acidlast UNTIL LCE;')
 end=text.index('acidlast:\n',start)
 init=f'      I1 = {LUT:#x};\n'
 for n in [4.,2.,1.5,4/27,.98]:
  init+=f'      R0 = 0x{int.from_bytes(struct.pack("<f",n),"little"):08x};\n      DM(I1,M6) = R0;\n'
 init+=f'      I1 = {LUT:#x};\n      R7 = 0x3f800000;\n      R12 = 0x7f800000;\n'
 loop=text[start:end]
 import re
 loop=re.sub(r'^      R(?:0|12) = 0x.*?\n','',loop,flags=re.M)
 def pair(a,b):
  nonlocal loop
  assert loop.count(a)==1,a
  loop=loop.replace(a,b)
 pair('COMP(R0,R12);','COMP(R0,R12), R0 = DM(0,I1);')
 pair('F6 = F6 + F12;','F6 = F6 + F7;')
 pair('F11 = RECIPS F6;', 'F11 = RECIPS F6, R0 = DM(1,I1);')
 pair('F5 = F5 * F14;', 'F5 = F5 * F14, R0 = DM(2,I1);')
 pair('F6 = F6 * F12;', 'F6 = F6 * F0, R0 = DM(4,I1);')
 pair('F5 = CLIP F5 BY F0;\n      F6 = F5 * F5;', 'F5 = CLIP F5 BY F0;\n      F6 = F5 * F5, R0 = DM(3,I1);')
 loop=loop.replace('F6 = F12 - F6;', 'F6 = F0 - F6;',1).replace('F6 = F12 - F6;', 'F6 = F7 - F6;')
 return text[:start]+init+loop+text[end:]
def acid(data):
 import acid143 as ac
 loc.p=p
 bank,=[a+b.index(ac.l.bank) for a,b in bs.load_regions(base) if ac.l.bank in b]
 old=ac.code(bank)
 assert bs.read_span(base,ac.FILTER,len(old))==old
 s=ladder((p/'filter143.src').read_text())
 (p/'acid144.src').write_text(s)
 _,raw,_=loc.assemble(s,sw(ac.FILTER));assert len(raw)<=4096
 print('ACID',len(old),len(raw))
 return raw
