from pathlib import Path
s=Path('../opt124d/filter124.py').read_text()
s=s.replace('  rd(14,14)','''  rd(14,14)
  # Keep broad settings close to unity. Boost narrow bands less than 1/k.
  fc(12,-1.65 if count==3 else -.48);f(0,14,'*',12)
  cn(0,'+',2.55 if count==3 else 1.39);f(14,14,'*',0)
''').replace("cn(5,'*',.24)","cn(5,'*',.49)")
s=s.replace("fc(12,.26);f(11,6,'*',12)", """# Restore bass with RES, taper compensation as drive rises.
 fc(12,-.29);f(11,5,'*',12);cn(11,'+',1.29);cn(11,'MAX',.26)
 f(11,6,'*',11)""").replace('rd(14,28);fc(15,.7)',"rd(14,28);g.fpass(15,7);cn(15,'-',1);cn(15,'*',.27);cn(15,'MIN',.70)")
Path('filter131.py').write_text(s)
s=s.replace("cn(6,'*',3.94)","cn(6,'*',3.74)").replace("cn(15,'MIN',.70)", "cn(15,'MIN',.70);rd(0,13);cn(0,'*',.38);f(15,15,'MAX',0)")
# Common soft knee above 0.75, no additional attenuation below the threshold.
s=s.replace(' def input_sample():',''' def headroom(n,tmp):
  e(f'F{tmp} = ABS F{n};');fc(12,.75)
  def knee():
   f(tmp,tmp,'-',12);cn(tmp,'*',4);cn(tmp,'+',1)
   e(f'F{tmp} = RECIPS F{tmp};');cn(tmp,'*',-.25);cn(tmp,'+',1)
   e(f'F{n} = F{tmp} COPYSIGN F{n};')
  g.if_(tmp,'GT',12,knee)
 def input_sample():''')
# Hardware loop tail must not contain a branch. Use the original clip instruction
# for exceptional levels, with the bound at full scale instead of four.
s=s.replace('fc(12,4);e(\'F13 = CLIP','fc(12,.98);e(\'F13 = CLIP').replace("f(5,5,'*',14);e('F5 = CLIP", "f(5,5,'*',14);fc(0,.98);e('F5 = CLIP")
s=s[:s.index(' def headroom(')]+s[s.index(' def input_sample():'):]
Path('filter131.py').write_text(s)
