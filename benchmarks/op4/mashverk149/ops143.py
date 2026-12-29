from loc115 import z
from op4_native import assemble
for op in ['R2 = FDEP R0 BY 2:9','R2 = R2 OR FDEP R0 BY 2:9','R0 = FEXT R8 BY 23:9','R0 = FEXT R8 BY 25:7, DM(I3,M6)=R2','R1 = FEXT R8 BY 0:25, I1 = R3','R1 = FEXT R8 BY 0:25, R6 = DM(I4,M6)','R1 = FEXT R8 BY 0:25, R6 = DM(0,I4)','F1 = FLOAT R1 BY R12, R2 = DM(0, I1)','R1 = ROT R1 BY R11, R0 = DM(0, I3)','F14 = F14 + F15, R2 = DM(I1, M6)','F8 = F8 + F9, I1 = R2','F8 = F8 + F9, R2=DM(1,I1)','F0 = F3 * F5, F9 = F10 - F12','R1 = R1 OR LSHIFT R1 BY R12','R1 = R1 OR LSHIFT R1 BY -8','R1 = R1 OR LSHIFT R1 BY R12, R0=DM(I3,M6)','R1 = FEXT R1 BY R11','R1 = FDEP R1 BY 2:9, R7 = DM(I4,M6)','R3 = TRUNC F8, DM(I3,M6)=F2','F4 = FLOAT R2 BY R12, I1=R0']:
 g=z.start('check');g.e(op+';');g.raw('.check..end:');g.raw('      .type check.,STT_FUNC;')
 try: print('OK',op,assemble(g.text())[1].hex())
 except BaseException as ex: print('NO',op,str(ex)[:70])
