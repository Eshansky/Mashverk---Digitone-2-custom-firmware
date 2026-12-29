from pathlib import Path
p=Path('synth142.py')
s=p.read_text().split('def build():')[0].replace('string142','string143').replace('logic142','logic143')
s=s.replace('def engine(logic):','''# Private to a single serial synth call. Same temporary L1 windows as VECTOR.
SCR=0x2e5260
TMP=0x2e5300
# The old WAVE L1 allocation was retired before HW142. Its first 132 bytes
# are part of a different boot block and are deliberately left alone.
LUT=0x2e1100
DIV=LUT+80
def tables():
 waves=[wv.bank[i:i+516] for i in range(0,len(wv.bank),516)]
 unique=list(dict.fromkeys(waves))
 assert len(waves)==20 and len(unique)==11
 ptr=[LUT+112+516*unique.index(w) for w in waves]
 blob=struct.pack('<20I8f',*ptr,*[1/d for d in range(1,9)])+b''.join(unique)
 for addr,w in zip(ptr,waves):assert blob[addr-LUT:addr-LUT+516]==w
 return blob+bytes(-len(blob)%32)
def engine(logic):''').replace('SCR+64','TMP')
s=s[:s.index('   get(3,1+k)')]+'''   get(3,1+k);g.lsh(3,3,2);c(10,DIV);i(3,10,'+',3)
   g.seti(1,3);g.ldi(5,0,1)
'''+s[s.index("   f(4,4,'*',5)\n  else:cn"):]
s=s.replace("c(10,wv.BANK+(0 if logic else 1032))","c(10,LUT+(0 if logic else 8))").replace('c(12,2064)','c(12,16)')
s=s.replace("   get(3,4+k);g.lsh(0,3,9);g.lsh(3,3,2);i(10,10,'+',0);i(10,10,'+',3)\n  else:", """   get(3,4+k);g.lsh(3,3,2);i(10,10,'+',3)
  g.seti(1,10);g.ldi(10,0,1)
  if not logic:""")
s=s[:s.index('  # XOR, AND')]+'''  # Only the selected truth table executes. Duplicate the 8-bit word
  # and extract an eight-bit window starting at bit (8 - SHFT).
  get(11,6);c(12,(8<<6)+8);i(11,12,'-',11)
  get(5,7);fc(4,.0046);f(5,5,'*',4)
  g.ldi(14,17,2);f(15,5,'-',14);fc(0,1/32);f(15,15,'*',0);g.sti(17,2,5)
  g.ldi(8,18,2);g.ldi(7,19,2)
  c(0,TMP);g.seti(1,0);buf(3);fc(4,.004);fc(5,.78);c(9,0);c(10,255)
  c(13,8);get(3,3)
  labels=[g.label('truth') for op in range(4)];done=g.label('dcstate')
  for op in (1,2,3):
   c(12,op);g.e('COMP(R3,R12);');g.jump('EQ',labels[op])
  for op,opr in enumerate(('XOR','AND','OR','AND')):
   g.place(labels[op]);key='bool'+str(op);begin(key)
   g.e('F14 = F14 + F15, R1 = DM(I1, M6);')
   g.e('R1 = R1 OR LSHIFT R1 BY R13, R0 = DM(0, I3);')
   g.e('R1 = FEXT R1 BY R11;');i(2,0,opr,1)
   if op==3:i(2,2,'XOR',10)
   g.float_(2,2,9);f(3,2,'-',8);f(12,3,'*',4);f(3,3,'-',7)
   g.e('F3 = F3 * F5, F8 = F8 + F12;')
   f(7,7,'+',3);f(2,7,'*',14);end(key);g.stpost(3,2)
   if op<3:g.jump('',done)
  g.place(done);g.sti(18,2,8);g.sti(19,2,7)
'''+s[s.index(' else:\n  # One 512'):]
s=s.replace("g.ldi(7,24,2);buf(3);begin('tone')","g.ldi(7,24,2);buf(3);buf(1);begin('tone')").replace("g.ldpost(0,3);f(14,14,'+',15);","g.e('F14 = F14 + F15, R0 = DM(I3, M6);');").replace("end('tone');g.stpost(4,7);","g.stpost(1,7);end('tone');g.stpost(4,7);")
s=s[:s.index("   get(10,9);c(11,511)")] + '''   # The base is naturally aligned to 2048 bytes. Deposit only
   # bits 0..8; the two masked pointers wrap independently at 511.
   get(10,9);c(12,0);c(13,1)
   c(0,TMP);g.seti(4,0)
   if k:g.seti(3,0)
   g.trunc(0,8);begin('tap'+str(k))
   if k:g.e('R2 = FDEP R0 BY 2:9, R6 = DM(I3, M6);')
   else:g.e('R2 = FDEP R0 BY 2:9;')
   i(2,10,'OR',2);g.e('F1 = FLOAT R0 BY R12, I1 = R2;')
   i(0,13,'+',0);g.e('R0 = FDEP R0 BY 2:9;')
   g.e('R0 = R10 OR R0, R2 = DM(0, I1);')
   g.e('F1 = F8 - F1, I1 = R0;')
   g.e('F8 = F8 + F9, R3 = DM(0, I1);')
   f(3,3,'-',2);f(3,3,'*',1);f(2,2,'+',3)
   if k:f(2,2,'+',6)
   end('tap'+str(k));g.e('R0 = TRUNC F8, DM(I4, M6) = R2;')
''' + s[s.index('  g.ldi(8,28,2)'):]
s=s[:s.index("  g.ldi(8,20,2);c(12,32)")] + """  # The dry copy is still in the output buffer in L1.
  buf(1);fc(6,.36);fc(7,.49);begin('mix')
  g.e('F14 = F14 + F15, R2 = DM(I1, M6);')
  g.e('F0 = F2 * F6, R3 = DM(I4, M6);')
  """ + s[s.index("f(3,3,'*',7);f(3,3,'-',0)"):]
Path('synth143.py').write_text(s)
