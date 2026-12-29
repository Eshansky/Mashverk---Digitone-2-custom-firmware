from pathlib import Path
import re
def sub(f,*pairs):
 p=Path(f);s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
sub('layout131.py',('# 18 is a legacy register byte. Keep the original physical record in kits.','# A fresh lane for SYNC. Never read the old octave setting as a switch.\nids[18],slots[18]=209,59'),('screen[18]=0',''),('slots[18]==41 and ids[18]==254','slots[18]==59 and ids[18]==209'))
sub('op4_cf.py',('11,12,6,7,8,9','11,12,6,8,9'),('("WAVE","WAV")','("RETIRED","---")'),('  for k,name in enumerate(names):s+=pages._rep(tag',"""  if tag=='spec':
   s+='.long spec2,spec2,230,231,0,0,0,0,0,0,10\\n'
   names=names+['SPECTRAL SHIFT']
  for k,name in enumerate(names):s+=pages._rep(tag"""))
sub('op4_trim.py',(' return s\ndef prune(root):',""" return s.replace('bne.s spec_more\\n    moveq #2','bne.s spec_more\\n    moveq #3').replace('bne.s spec_next\\n    move.l %sp@(16),%d0\\n    cmpi.l #2','bne.s spec_next\\n    move.l %sp@(16),%d0\\n    cmpi.l #3')
def prune(root):"""))
for f in ['bootcf119.py','boot.sh','auto119.py']:
 p=Path(f);s=p.read_text();p.write_text(re.sub(r'(?<![\da-fA-F])140(?![\da-fA-F])','141',s))
s=Path('../opt116b/voice116.py').read_text()
s=s.replace('SPEC=0x200e6000','SPEC=0x200c6e00')
s=s.replace(' g.ld(0,C[\'sbase\'])',""" # Shift only the overtones. A centred control is exactly neutral.
 if not vector:
  for n,sl in enumerate((53,54)):
   frame48.fetch(g,sl);c(12,32512);i(4,4,'MIN',12)
   c(12,-8);g.float_(4,4,12)
   if n==0:
    cn(4,'-',64);fc(12,0);g.if_(4,'GT',12,lambda:cn(4,'*',64/63))
    cn(4,'*',1/128)
   else:
    cn(4,'*',1/127);fc(12,1);f(4,12,'-',4)
   put(17+n,4)
 g.ld(0,C['sbase'])""")
s=s.replace("cn(4,'*',k+1);mem(4,'*',16)","cn(4,'*',k+1)\n   if k:mem(4,'+',17)\n   mem(4,'*',16)")
s=s.replace("   c(10,ft.SINE)\n  # Smoothly","   if (k+1)%3==0:mem(5,'*',18)\n   c(10,ft.SINE)\n  # Smoothly")
Path('spec141.py').write_text(s)
