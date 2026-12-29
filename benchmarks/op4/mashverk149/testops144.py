from kernel import *
for line in ['F2 = F2 * F3, R3 = DM(0,I1);','F1 = ABS F2, R12=DM(9,I1);','R9 = PASS R9, R0 = DM(12,I1);','R0 = TRUNC F2, R12 = DM(12,I1);','F2 = F2 * F12, R12 = DM(7,I1);','F3 = F3 - F11, R1=DM(5,I1);','IF EQ R10 = R10 - R10;','F1 = F1 + F2, R12 = I3;','R0 = MAX(R0, R1), R1 = DM(I1, M6);']:
 try:
  g=z.start('op144');g.e(line);print(line,len(loc.asm(g,'op144',0x200adc60)))
 except Exception as ex:print(line,str(ex)[:90])
