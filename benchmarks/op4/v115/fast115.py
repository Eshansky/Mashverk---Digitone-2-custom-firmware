from pathlib import Path
p=Path(__file__).parent
s=(p/'proto_syn.py').read_text().replace("  g.ld(0,C['buf']);g.seti(4,0)", """  # One voice at a time. Keep sums in 32 private unused words of L1.
  last=k==(3 if vector else 7)
  c(0,0x2e5300);g.seti(4,0)
  if last:g.ld(0,C['buf']);g.seti(3,0)""").replace("  if k:g.ldi(6,0,4);f(2,2,'+',6)","""  if last:g.ldpost(6,4);f(2,2,'+',6)
  elif k:g.ldi(6,0,4);f(2,2,'+',6)""").replace('g.stpost(4,2)','g.stpost(3 if last else 4,2)')
(p/'synth115.py').write_text(s)
s=(p/'proto_disp.py').read_text().replace(' def rd(r,k):g.ldi(r,k,2)',''' # This scratch is not persistent. Do not touch the old state at 29 and 30.
 used=[22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,39]
 for k in used:g.ldi(0,k,2);g.st(0x2e5260+4*(k-22),0)
 def rd(r,k):
  if k<22:g.ldi(r,k,2)
  else:g.ld(r,0x2e5260+4*(k-22))''').replace(' def wr(k,r):g.sti(k,2,r)',' def wr(k,r):g.st(0x2e5260+4*(k-22),r)').replace('SCR+','0x2e52d0+').replace(' g.jump_abs(\'\',end',""" for k in used:g.ld(0,0x2e5260+4*(k-22));g.sti(k,2,0)
 g.jump_abs('',end""")
(p/'disp115.py').write_text(s)
