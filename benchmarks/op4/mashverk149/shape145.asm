.SECTION/PM seg_pmco;
.GLOBAL shape145.;
shape145.:
      DM(0x200e8aa8) = R9;
      R0 = I0;
      DM(0x200e8aac) = R0;
      R0 = 0x0;
      DM(0x200e8ab0) = R0;
.GLOBAL side.;
side.:
      R0 = DM(0x200e8aac);
      I0 = R0;
      R0 = DM(0x200e8aa8);
      I2 = R0;
      R0 = DM(0x200e8a8c);
      R0 = LSHIFT R0 BY 1;
      R1 = DM(0x200e8ab0);
      R12 = PASS R0;
      R0 = R12 + R1;
      R0 = LSHIFT R0 BY 8;
      R12 = 0x20092400;
      R0 = R12 + R0;
      I3 = R0;
      R7 = DM(2, I2);
      R1 = LSHIFT R1 BY 7;
      R12 = PASS R7;
      R7 = R12 + R1;
      I4 = R7;
      I5 = R7;
      R0 = DM(1, I2);
      R0 = LSHIFT R0 BY 8;
      R1 = DM(6, I0);
      R0 = R0 OR R1;
      R1 = DM(62, I3);
      DM(62, I3) = R0;
      COMP(R0,R1);
      IF NE JUMP 0xbc9656;                   // -> reset.
      R0 = DM(63, I3);
      R1 = DM(0x200e8aa4);
      R0 = R1 - R0;
      R12 = 0x1;
      COMP(R0,R12);
      IF LE JUMP 0xbc9660;                   // -> alive.
.GLOBAL reset.;
reset.:
      I1 = I3;
      R0 = 0x0;
      LCNTR = 62, DO refresh UNTIL LCE;
refresh:
      DM(I1, M6) = F0;
.GLOBAL alive.;
alive.:
      R0 = DM(0x200e8aa4);
      DM(63, I3) = R0;
      R0 = DM(9, I0);
      R0 = LSHIFT R0 BY -7;
      R12 = 0x1;
      R0 = R0 AND R12;
      R1 = DM(0x200e8ad0);
      COMP(R0,R1);
      IF NE JUMP 0xbc96ff;                   // -> redux.
      R0 = DM(9, I0);
      R12 = 0x7f7f;
      R0 = R0 AND R12;
      R12 = 0x7f;
      COMP(R0,R12);
      IF EQ JUMP 0xbc96ff;                   // -> redux.
      R6 = DM(9, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R7 = DM(9, I0);
      R7 = R7 AND R12;
      R12 = PASS R6;
      R7 = R12 + R7;
      R8 = DM(23, I0);
      R12 = 0x7f;
      R8 = R8 AND R12;
      R8 = PASS R8;
      IF EQ JUMP 0xbc9699;                   // -> wr_shape145_else_1.
      JUMP 0xbc969b;                         // -> spread.
.GLOBAL wr_shape145_else_1.;
wr_shape145_else_1.:
      R8 = 0x40;
.GLOBAL spread.;
spread.:
      R8 = LSHIFT R8 BY -1;
      R12 = -0x20;
      R8 = R12 + R8;
      R0 = DM(0x200e8ab0);
      R0 = PASS R0;
      IF NE JUMP 0xbc96ac;                   // -> wr_shape145_else_2.
      JUMP 0xbc96b0;                         // -> left.
.GLOBAL wr_shape145_else_2.;
wr_shape145_else_2.:
      R12 = 0x0;
      R8 = R12 - R8;
.GLOBAL left.;
left.:
      R6 = R8 + R6;
      R7 = R8 + R7;
      R12 = 0x0;
      R6 = MAX(R6, R12);
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x20094800;
      R6 = R12 + R6;
      I1 = R6;
      R6 = DM(1, I1);
      R12 = 0x0;
      R7 = MAX(R7, R12);
      R12 = 0x7f;
      R7 = MIN(R7, R12);
      R7 = LSHIFT R7 BY 4;
      R12 = 0x20094800;
      R7 = R12 + R7;
      I1 = R7;
      R7 = DM(1, I1);
      R8 = DM(32, I3);
      R9 = DM(33, I3);
      LCNTR = 32, DO baseend UNTIL LCE;
      R0 = DM(I4, M6);
      F1 = F0 - F8;
      F2 = F1 * F6;
      F8 = F8 + F2;
      F1 = F1 - F9;
      F1 = F1 * F7;
      F9 = F9 + F1;
baseend:
      DM(I5, M6) = F9;
      DM(32, I3) = R8;
      DM(33, I3) = R9;
.GLOBAL redux.;
redux.:
      R0 = DM(19, I0);
      R0 = LSHIFT R0 BY -7;
      R12 = 0x1;
      R0 = R0 AND R12;
      R1 = DM(0x200e8ad0);
      COMP(R0,R1);
      IF NE JUMP 0xbc97b8;                   // -> drive.
      R6 = DM(19, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R7 = DM(20, I0);
      R7 = LSHIFT R7 BY -8;
      R7 = R7 AND R12;
      R0 = R6 OR R7;
      IF EQ JUMP 0xbc97b8;                   // -> drive.
      R14 = DM(0x200e8ab0);
      R13 = DM(2, I2);
      R14 = LSHIFT R14 BY 7;
      R13 = R14 + R13;
      I4 = R13;
      I5 = R13;
      R6 = PASS R6;
      IF NE JUMP 0xbc9736;                   // -> wr_shape145_else_3.
      JUMP 0xbc9763;                         // -> onlyrate.
.GLOBAL wr_shape145_else_3.;
wr_shape145_else_3.:
      R6 = LSHIFT R6 BY -3;
      R12 = 0xf;
      R6 = R12 - R6;
      R12 = 0x1;
      R6 = LSHIFT R12 BY R6;
      R12 = 0x0;
      F6 = FLOAT R6 BY R12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 * F12;
      R12 = 0x7ef311c7;
      R10 = R12 - R6;
      F13 = F6 * F10;
      R12 = 0x40000000;                 // 2.0
      F13 = F12 - F13;
      F10 = F10 * F13;
      F13 = F6 * F10;
      F13 = F12 - F13;
      F10 = F10 * F13;
      F13 = F6 * F10;
      F13 = F12 - F13;
      F10 = F10 * F13;
      JUMP 0xbc9765;                         // -> both.
.GLOBAL onlyrate.;
onlyrate.:
      R6 = 0x0;
.GLOBAL both.;
both.:
      R8 = DM(34, I3);
      R9 = DM(35, I3);
      R7 = R7 * R7 (SSI);
      R7 = LSHIFT R7 BY -7;
      R12 = 0x1;
      R7 = R12 + R7;
      R12 = 0x0;
      R6 = PASS R6;
      IF NE JUMP 0xbc977b;                   // -> wr_shape145_else_4.
      JUMP 0xbc979f;                         // -> nobits.
.GLOBAL wr_shape145_else_4.;
wr_shape145_else_4.:
      LCNTR = 32, DO resend1 UNTIL LCE;
      R0 = DM(I4, M6);
      F0 = F0 * F6;
      R0 = FIX F0 BY R12;
      F0 = FLOAT R0 BY R12;
      F0 = F0 * F10;
      R8 = R8 - 1;
      IF LE R9 = PASS R0;
      R8 = PASS R8;
      IF LE R8 = PASS R7;
resend1:
      DM(I5, M6) = F9;
      JUMP 0xbc97b4;                         // -> bitend.
.GLOBAL nobits.;
nobits.:
      LCNTR = 32, DO resend0 UNTIL LCE;
      R0 = DM(I4, M6);
      R8 = R8 - 1;
      IF LE R9 = PASS R0;
      R8 = PASS R8;
      IF LE R8 = PASS R7;
resend0:
      DM(I5, M6) = F9;
.GLOBAL bitend.;
bitend.:
      DM(34, I3) = R8;
      DM(35, I3) = R9;
.GLOBAL drive.;
drive.:
      R0 = DM(21, I0);
      R0 = LSHIFT R0 BY -7;
      R12 = 0x1;
      R0 = R0 AND R12;
      R1 = DM(0x200e8ad0);
      COMP(R0,R1);
      IF NE JUMP 0xbc9816;                   // -> done.
      R6 = DM(21, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = PASS R6;
      IF NE JUMP 0xbc97d6;                   // -> wr_shape145_else_5.
      JUMP 0xbc9816;                         // -> done.
.GLOBAL wr_shape145_else_5.;
wr_shape145_else_5.:
      R14 = DM(0x200e8ab0);
      R13 = DM(2, I2);
      R14 = LSHIFT R14 BY 7;
      R13 = R14 + R13;
      I4 = R13;
      I5 = R13;
      R12 = 0x0;
      F6 = FLOAT R6 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F6 = F6 * F12;
      F6 = F6 * F6;
      R12 = 0x41700000;                 // 15.0
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      R10 = 0x3fc00000;                 // 1.5
      R11 = 0x3e17b426;                 // 0.14814814925193787
      LCNTR = 32, DO drvlast UNTIL LCE;
      R0 = DM(I4, M6);
      F0 = F0 * F6;
      F0 = CLIP F0 BY F10;
      F1 = F0 * F0;
      F1 = F1 * F11;
      F1 = F12 - F1;
      F0 = F0 * F1;
drvlast:
      DM(I5, M6) = F0;
.GLOBAL done.;
done.:
      R0 = DM(0x200e8ab0);
      R0 = R0 + 1;
      DM(0x200e8ab0) = R0;
      R12 = 0x2;
      COMP(R0,R12);
      IF LT JUMP 0xbc960d;                   // -> side.
      R9 = DM(0x200e8aa8);
      I2 = R9;
      R0 = DM(0x200e8aac);
      I0 = R0;
      R7 = DM(2, I2);
      R0 = DM(0x200e8ad0);
      R0 = PASS R0;
      IF NE JUMP 0xbc9839;                   // -> wr_shape145_else_6.
      JUMP 0xbf65cf;                    // filter
.GLOBAL wr_shape145_else_6.;
wr_shape145_else_6.:
      JUMP 0xbf65d2;                    // insert
.shape145..end:
      .type shape145.,STT_FUNC;
