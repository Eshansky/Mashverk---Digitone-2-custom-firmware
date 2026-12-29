"""Common audio guard and ring layout for Tape and Reverse."""
# 128 floats per physical lane. The largest head offset is 88 + 6, plus 1 interpolation tap.
HISTORY=0x200db700
STRIDE=528
def audio(g):
 g.e('R5 = DM(I4,M6);')
 g.iconst(12,0x7f800000)
 g.iop(0,5,'AND',12)
 g.e('COMP(R0,R12);')
 g.e('IF EQ R5 = R5 - R5;')

